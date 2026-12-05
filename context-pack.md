# CONTEXT PACK: INTELLIGENT MEDICAL RECORD SYSTEM (IMRS)

**Tài liệu gói ngữ cảnh chuẩn dùng cho prompt kiến trúc (CMU-SE 403: Lab 4 – Lab 7)**  
**Dự án:** Intelligent Medical Record System (IMRS) — Hệ thống Bệnh án Thông minh  
**Đơn vị:** Viện Đào tạo Quốc tế (OIE) — Đại học Duy Tân | **Tác giả:** Nguyễn Văn Chinh  

---

## 1. Bối cảnh Hệ thống & Mục tiêu Nghiệp vụ

- **Mục tiêu IMRS:** Tự động hóa tiếp nhận, số hóa và khai thác hồ sơ bệnh án đa định dạng (PDF quét, ảnh đơn thuốc viết tay, tệp ghi âm giọng nói bác sĩ) tại các bệnh viện tuyến tỉnh/trung ương; giảm 40-50% thời gian nhập liệu hành chính cho y bác sĩ.
- **Tính năng mới bổ sung (Lab 4):** "Trợ lý tra cứu phác đồ điều trị" theo kiến trúc RAG (Retrieval-Augmented Generation) trên kho ~5.000 tài liệu PDF nội bộ (phân định rõ: phác đồ chuyên môn dành riêng cho bác sĩ vs tài liệu hướng dẫn dành cho bệnh nhân).
- **Tính năng mở rộng (Lab 6):** "Trợ lý hành chính lâm sàng đa tác nhân" (Clinical Assistant Agent Network - CAAN) hỗ trợ tóm tắt bệnh án, đối soát tương tác thuốc và lập lịch khám.

---

## 2. Ràng buộc Kiến trúc Cốt lõi (Architectural Constraints)

- **TC-01 (Phần cứng tính toán AI duy nhất):** Hệ thống chỉ sở hữu **duy nhất 1 máy chủ trang bị 1 card GPU NVIDIA GeForce RTX 4090 (24GB VRAM)**. Toàn bộ các mô hình suy luận (Whisper STT, BioBERT NER, Embedding đa ngôn ngữ, và LLM RAG) phải chia sẻ chung 24GB VRAM này. Đòi hỏi kỹ thuật lượng tử hóa (quantization), quản lý vòng đời bộ nhớ, điều phối xếp hàng (Backpressure) và Dynamic Batching.
- **TC-02 (Mạng nội bộ cô lập tuyệt đối - Air-Gapped Network):** Cấm hoàn toàn mọi kết nối Internet ra ngoài; cấm gọi API tới bất kỳ dịch vụ đám mây công cộng nào (OpenAI, Anthropic, AWS, Google Cloud). Mọi dữ liệu bệnh án, vector store, cơ sở dữ liệu và mô hình AI phải chạy 100% On-Premise nội bộ bệnh viện.
- **TC-03 (Hệ sinh thái Mã nguồn mở):** 100% phần mềm và thư viện sử dụng là mã nguồn mở (Open-Source), loại bỏ phí bản quyền phần mềm độc quyền: PostgreSQL 16, Qdrant 1.9, RabbitMQ 3.13, PyTorch/vLLM/Ollama, Python 3.10+.
- **BC-01 (Ràng buộc Ngân sách):** Tổng ngân sách đầu tư phần cứng và triển khai tối đa **$15.000 USD**.
- **BC-02 (Ràng buộc Tiến độ):** Hoàn thành phát triển, thử nghiệm lâm sàng và nghiệm thu trong **4 tháng**.

---

## 3. Kịch bản Thuộc tính Chất lượng (ASR Scenarios - CMU SEI)

1. **ASR-PERF-01 (Hiệu năng suy luận giờ cao điểm):**
   - *Kịch bản:* Trong giờ cao điểm lâm sàng (100 kết nối đồng thời), bác sĩ gửi truy vấn RAG hoặc tải âm thanh lời dặn.
   - *Phản hồi & Thước đo:* Với truy vấn RAG, thời gian sinh token đầu tiên **$TTFT \le 1.5$s**, tốc độ sinh $\ge 15$ tokens/s. Với tệp âm thanh ghi âm, phản hồi xác nhận nhận việc **$T_{ack} \le 120$ms** (HTTP 202 Accepted), giải tỏa đỉnh tải trong $\le 5$ phút, tỷ lệ lỗi timeout $< 0.1\%$.
2. **ASR-SEC-01 (Bảo mật & Bảo vệ dữ liệu nhạy cảm PII):**
   - *Kịch bản:* Người dùng nội bộ hoặc tài khoản bị xâm nhập cố tình trích xuất thông tin định danh bệnh nhân (PII: Tên, CCCD, Điện thoại, Địa chỉ) hoặc thực hiện Prompt Injection.
   - *Phản hồi & Thước đo:* Bộ lọc biên `PIIRedactor` và `AccessPolicy` phát hiện và khử/chặn trong **$\le 50$ms**; **Tỷ lệ rò rỉ dữ liệu PII ra bên ngoài: 0.0%**; 100% sự kiện vi phạm được ghi vào Security Audit Log.
3. **ASR-AVAIL-01 (Tính sẵn sàng & Chịu lỗi khi sự cố mô hình AI):**
   - *Kịch bản:* Tiến trình LLM GPU bị crash đột ngột do tràn bộ nhớ (CUDA Out-Of-Memory) hoặc quá tải trong ca trực cấp cứu.
   - *Phản hồi & Thước đo:* Kích hoạt Circuit Breaker, tự động chuyển đổi sang mô hình dự phòng chạy trên CPU (Fallback Worker) trong thời gian **$\le 3.0$s**; **Tỷ lệ sập ứng dụng chính: 0.0%**; thông báo trạng thái suy giảm dịch vụ rõ ràng cho bác sĩ trong $\le 1.0$s.

---

## 4. Danh mục Thành phần Hiện hữu (Đã chuẩn hóa tại Lab 1 – Lab 3)

- **Tầng Trình diễn (Presentation Layer):** `SpeechInterface`, `WebUIController` (Web Client React / Browser).
- **Tầng Nghiệp vụ (Business Logic Layer):** `APIGateway` (Reverse Proxy / FastAPI), `RecordParser`, `PIIRedactor` (khử định danh PII trước khi gửi tới AI), `QueryOrchestrator` (điều phối RAG), `TranscriptionWorker Pool` (xử lý âm thanh Whisper bất đồng bộ).
- **Tầng Truy cập Dữ liệu (Persistence Layer):** `RelationalDBConnector` (PostgreSQL DAO), `VectorDBConnector` (Qdrant Client).
- **Tầng Dữ liệu & Lưu trữ (Data & Messaging):** `PostgreSQL 16` (Medical Records, AI Audit Logs), `Qdrant 1.9` (Vector Store + Metadata), `RabbitMQ 3.13` (Message Queue + Dead-Letter Queue).
- **Giao thức tương tác:** `HTTPS/TLS 1.3`, `AMQP 0-9-1`, `gRPC/REST`, `SQL/TCP Port 5432`.
