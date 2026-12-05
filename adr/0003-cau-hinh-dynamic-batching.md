# ADR-0003: Cấu Hình Chiến Thuật Dynamic Batching Cho LLM Serving Gateway

**Dự án:** Intelligent Medical Record System (IMRS)  
**Tác giả:** Nguyễn Văn Chinh (MSSV: 29211165254)  
**Kiến trúc sư phần mềm AI:** Antigravity  

---

## Status

**Accepted** (2026-11-14)

---

## Context (Bối cảnh và Động lực Kiến trúc)

Trong giờ cao điểm khám bệnh tại bệnh viện đa khoa, khoảng **100 bác sĩ** sử dụng đồng thời giao diện IMRS để tra cứu phác đồ điều trị và đối soát tương tác thuốc. Ước tính trung bình mỗi bác sĩ gửi 1 câu hỏi mỗi 30 giây, dẫn tới tốc độ yêu cầu đến (Arrival Rate) tại gateway là:
$$\lambda = \frac{100 \text{ bác sĩ}}{30 \text{ giây}} \approx 3.33 \text{ req/s}$$

Hệ thống phải đối mặt với hai ràng buộc kiến trúc trái ngược:

1. **Ràng buộc Phần cứng hữu hạn (TC-01):** Hệ thống chỉ trang bị **duy nhất 1 GPU NVIDIA GeForce RTX 4090 (24GB VRAM)**. Mọi yêu cầu suy luận LLM đều phải xếp hàng qua một card đồ họa duy nhất này.
2. **Kịch bản Thuộc tính Chất lượng (ASR-PERF-01):** Thời gian sinh token đầu tiên phải đạt **$TTFT \le 1.5$s**.

Thời gian GPU xử lý một lô suy luận (Inference Execution Time) đo lường thực tế trên mô hình Llama-3-8B-Instruct (lượng tử hóa AWQ 4-bit) như sau:

- Xử lý đơn lẻ (Lô 1 yêu cầu): mất $0.40$ giây.
- Xử lý gộp 4 yêu cầu (Lô 4 yêu cầu): mất $0.60$ giây.
- Xử lý gộp 8 yêu cầu (Lô 8 yêu cầu): mất $0.90$ giây.

Nếu không có cơ chế gom lô (Batch size = 1), thông lượng phục vụ tối đa của GPU chỉ là:
$$\mu_{\text{batch}=1} = \frac{1}{0.40\text{s}} = 2.50 \text{ req/s}$$
Hệ số sử dụng GPU là:
$$\rho = \frac{\lambda}{\mu} = \frac{3.33}{2.50} = 1.33 > 1.0$$
Vì $\rho > 1.0$, hệ thống rơi vào trạng thái quá tải không ổn định, hàng đợi yêu cầu sẽ tăng vô hạn (Queue Explosion) và làm sập toàn bộ dịch vụ, vi phạm nghiêm trọng ASR-PERF-01 và ASR-AVAIL-01.

Do đó, bắt buộc phải áp dụng chiến thuật **Dynamic Batching** (quản lý nhu cầu tại cổng vào) để nâng thông lượng xử lý của GPU mà vẫn duy trì độ trễ trong ngưỡng cho phép.

---

## Decision (Quyết định Kiến trúc)

Chúng tôi quyết định áp dụng cơ chế **Dynamic Batching với cửa sổ thời gian kép (Dual-Trigger Dynamic Batching)** tại thành phần `BatchScheduler` thuộc `LLM Serving Gateway`, với bộ tham số chuẩn hóa:

- **Kích thước lô tối đa mục tiêu (MAX_BATCH_SIZE):** `4` yêu cầu / lô.
- **Thời gian chờ gom lô tối đa (MAX_WAIT_TIME):** `50` mili-giây ($0.05$ giây).
- **Ngưỡng kích hoạt xả lô (Flush Trigger):** Lô yêu cầu được gửi ngay lập tức tới GPU khi thỏa mãn một trong hai điều kiện (điều kiện nào đến trước):
  1. Hàng đợi gom đủ `4` yêu cầu.
  2. Đồng hồ đếm ngược chạm mốc `50 ms` kể từ khi yêu cầu đầu tiên trong lô đến.
- **Cơ chế bộc phát tải đỉnh (Burst Auto-Scaling):** Khi số lượng yêu cầu trong hàng đợi chờ vượt quá `8` yêu cầu, `BatchScheduler` tự động mở rộng tạm thời kích thước lô lên `MAX_BATCH_SIZE = 8` và rút ngắn `MAX_WAIT_TIME = 20 ms` để tăng vọt thông lượng lên $8.89$ req/s nhằm giải tỏa dồn ứ tức thì.

---

## Alternatives Considered (Các Phương Án Đã Xem Xét & Lý Do Loại Bỏ)

### Phương án 1: Xử lý tức thì không gom lô (Batch size = 1 / Immediate Processing)

- **Mô tả:** Mỗi khi có một yêu cầu đến, đẩy ngay vào GPU để suy luận lập tức nhằm đạt độ trễ cá nhân thấp nhất ($0.40$s).
- **Lý do loại bỏ:**
  - **SẬP HỆ THỐNG DO QUÁ TẢI ($\rho = 1.33$):** Thông lượng tối đa chỉ đạt $2.50$ req/s, nhỏ hơn tải đến $3.33$ req/s. Hàng đợi sẽ phình to liên tục; sau 10 phút cao điểm, độ trễ chờ đợi trong hàng đợi sẽ vượt quá 60 giây và gây lỗi HTTP 504 Gateway Timeout trên diện rộng.

### Phương án 2: Gom lô cố định kích thước lớn (Batch size = 8, MAX_WAIT_TIME = 500ms)

- **Mô tả:** Luôn chờ cho đến khi gom đủ 8 yêu cầu hoặc chờ tối đa 500ms để tối ưu hóa triệt để thông lượng GPU ($\mu = 8.89$ req/s, $\rho = 0.38$).
- **Lý do loại bỏ:**
  - **VI PHẠM NGƯỠNG ĐỘ TRỄ $TTFT \le 1.5$s:** Nếu phải chờ gom lô mất tới $500$ms, cộng với thời gian chạy GPU $900$ms, độ trễ xử lý suy luận đã lên tới $1.400$ms. Khi cộng thêm độ trễ mạng, xác thực JWT, và tìm kiếm vector RAG ($30$ms), tổng thời gian $TTFT$ chắc chắn vượt ngưỡng $1.5$s, làm suy giảm nghiêm trọng trải nghiệm thao tác của bác sĩ.

---

## Consequences (Hệ Quả Kiến Trúc & Đánh Đổi)

### Hệ quả tích cực (Positive Consequences)

1. **Hệ số sử dụng GPU lý tưởng ($\rho = 0.50$):** Với lô 4 yêu cầu, thông lượng tối đa đạt $\mu = 4 / 0.60\text{s} = 6.67$ req/s, gấp đôi tốc độ tải đến $3.33$ req/s. GPU vận hành ở mức $50\%$ công suất, hàng đợi luôn được giải phóng rỗng trong thời gian cực ngắn.
2. **Đảm bảo thỏa mãn ASR-PERF-01:** Thời gian chờ tối đa chỉ là $50$ms. Thời gian chạy GPU cho cả lô là $600$ms. Tổng thời gian suy luận là $650$ms, để lại khoảng an toàn lên tới $850$ms cho các tác vụ RAG và streaming token, bảo đảm $100\%$ đạt mục tiêu $TTFT \le 1.5$s.
3. **Tiết kiệm điện năng và chống nóng GPU (TC-01):** Tránh hiện tượng GPU bị kích hoạt ngắt quãng liên tục ở tần số cao cho các yêu cầu đơn lẻ.

### Hệ quả tiêu cực & Rủi ro kiến trúc (Negative Consequences - Tự phân tích)

1. **Độ trễ phạt nhẹ trong giờ thấp điểm (Night-shift Latency Penalty):** Vào ca trực đêm khi chỉ có 1 bác sĩ gửi câu hỏi, hệ thống vẫn phải chờ hết `50 ms` của `MAX_WAIT_TIME` trước khi xả lô (thay vì xử lý ngay tại mốc 0ms).
2. **Phức tạp hóa mã nguồn bộ điều phối:** Cần quản lý vòng lặp bất đồng bộ (`asyncio.Queue` và `asyncio.Event`) có xử lý hủy tác vụ (Task Cancellation) khi bác sĩ hủy kết nối giữa chừng.

### Việc cần làm tiếp theo (Follow-ups & Mitigations)

- Triển khai `BatchScheduler` bằng Python `asyncio` với bộ đệm hàng đợi có giới hạn kích thước (`maxsize=128`).
- Cấu hình Prometheus metrics theo dõi: `llm_batch_size_histogram`, `llm_wait_time_ms`, `llm_gpu_utilization_ratio`.
