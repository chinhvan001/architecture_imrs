# Hồ sơ Kiến trúc Phần mềm (Software Architecture Document — SAD)

**Hệ thống:** Intelligent Medical Record System (IMRS) — Hệ thống Bệnh án Thông minh  
**Môn học:** CMU-SE 403 — Kiến trúc và Thiết kế Phần mềm (Tích hợp AI/ML)  
**Đơn vị:** Viện Đào tạo Quốc tế (OIE) — Đại học Duy Tân  
**Sinh viên thực hiện:** Nguyễn Văn Chinh (MSSV: 29211165254)  
**Phiên bản tài liệu:** 1.0 (Đồng bộ Lab 1–7, tháng 11/2026)

---

## Executive Summary

Hệ thống Bệnh án Thông minh (**IMRS**) giải quyết hai nút thắt lớn nhất tại bệnh viện đa khoa: quá tải hành chính lâm sàng và rủi ro sai sót khi xử lý hồ sơ phi cấu trúc. Hiện nay, bác sĩ mất **40%–50% thời gian thăm khám** để ghi chép thủ công đơn thuốc, tóm tắt bệnh án và nhập liệu vào HIS/EHR. Đồng thời, nhiều hồ sơ tồn tại dưới dạng bản quét PDF, ảnh chụp đơn thuốc hoặc tệp ghi âm, gây chậm trễ tra cứu và tiềm ẩn sai lệch liều lượng.

**Giá trị và Lợi ích (ROI):** IMRS tự động hóa ba quy trình trọng yếu: (1) số hóa và bóc tách thông tin y khoa từ hồ sơ giấy/ảnh chụp; (2) chuyển đổi lời dặn ghi âm thành văn bản cấu trúc chạy ngầm, không làm gián đoạn khám bệnh; và (3) cung cấp trợ lý tra cứu phác đồ điều trị tức thì kèm trích dẫn tài liệu chuẩn của Bộ Y tế. Nhờ xử lý bất đồng bộ, hệ thống tiếp nhận tệp ghi âm trong dưới **0,12 giây** và trả lời tra cứu phác đồ đầu tiên trong **1,2–1,5 giây**, giải phóng đáng kể thời gian cho bác sĩ.

**An toàn Dữ liệu (Air-Gapped) và Kiểm soát Con người (Human-in-the-Loop):** Toàn bộ IMRS vận hành **100% trong mạng nội bộ cô lập (Air-Gapped)**, tuyệt đối không kết nối Internet hay gửi dữ liệu bệnh nhân lên đám mây công cộng, tuân thủ nghiêm ngặt Luật Khám bệnh, chữa bệnh. Thông tin định danh cá nhân (họ tên, số điện thoại, căn cước) được tự động che giấu trước khi đưa vào AI. Đặc biệt, IMRS áp dụng nguyên tắc **Human-in-the-Loop**: AI chỉ tạo bản nháp gợi ý; mọi thao tác đặt lịch tái khám, chỉnh sửa bệnh án hay đề xuất đơn thuốc đều bắt buộc bác sĩ trực tiếp kiểm tra và bấm nút xác nhận mới có hiệu lực.

**Ngân sách, Hạ tầng và Lộ trình 4 Tháng:** IMRS sử dụng hoàn toàn phần mềm mã nguồn mở trên hạ tầng gọn nhẹ gồm **duy nhất 1 card GPU NVIDIA RTX 4090 (24GB VRAM)** đặt tại bệnh viện. Tổng chi phí đầu tư nằm trong hạn mức **<= 15.000 USD**, không phát sinh phí thuê bao hàng tháng. Dự án triển khai theo mô-đun độc lập trong **4 tháng**: Tháng 1 dựng hạ tầng nội bộ và cổng bảo mật; Tháng 2 hoàn thiện số hóa hồ sơ và ghi âm; Tháng 3 tích hợp trợ lý tra cứu phác đồ; Tháng 4 kiểm thử chịu tải, diễn tập an ninh và bàn giao.

**Rủi ro Chính và Kiểm soát:** Ba rủi ro trọng tâm gồm quá tải GPU khi dùng đồng thời, lộ tài liệu mật sai thẩm quyền và AI suy diễn sai. Hệ thống khắc phục bằng xếp hàng thông minh, lọc phân quyền ngay tại kho dữ liệu, hộp cát cô lập tuyệt đối khi chạy mã phân tích và tự động chuyển sang mô hình dự phòng khi GPU gặp sự cố.

<!-- SV kiểm & sửa: Đã đối soát toàn bộ số liệu Executive Summary với README.md và LAB1_REPORT.md (40-50% thời gian, 1x RTX 4090, <= 15.000 USD, 4 tháng, Air-Gapped, HITL). -->

---

## So sánh Phong cách Viết cho Hai Đối tượng (Dual-Audience Style Comparison)

Tài liệu SAD này phục vụ đồng thời hai nhóm độc giả có mục tiêu khác nhau: **Ban Giám đốc Bệnh viện** (đọc mục *Executive Summary*) và **Đội ngũ Kỹ thuật / Kiến trúc sư Phần mềm** (đọc các mục *1–12 theo chuẩn arc42*). Bảng dưới đây tổng hợp cách AI điều chỉnh văn phong và các điểm sinh viên đã hiệu chỉnh:

| Tiêu chí so sánh | Đối tượng Quản lý (Executive Summary) | Đối tượng Kỹ thuật (Mục 1–12 arc42) |
| :--- | :--- | :--- |
| **Mục tiêu đọc** | Ra quyết định đầu tư, phê duyệt ngân sách <= 15.000 USD, đánh giá rủi ro pháp lý và tiến độ 4 tháng. | Triển khai, bảo trì, kiểm định kiến trúc, vận hành LLMOps và truy vết quyết định thiết kế. |
| **Ngôn ngữ & Thuật ngữ** | Tiếng Việt phổ thông, tránh thuật ngữ kỹ thuật (diễn giải *Air-Gapped* thành "mạng nội bộ cô lập", *HITL* thành "bác sĩ kiểm soát cuối cùng"). | Thuật ngữ chuẩn CMU SEI & arc42 (`TTFT <= 1.5s`, `Metadata Pre-Filtering`, `Dynamic Batching`, `K-S Test`, `Two-Phase Commit`). |
| **Cách trình bày số liệu** | Tập trung vào tác động nghiệp vụ và chi phí (40–50% thời gian khám, < 0,12s phản hồi, <= 15.000 USD, 4 tháng). | Định lượng chi tiết theo công thức và benchmark (`T_ack = 95ms`, `rho = 0.50`, `16.4 GB / 24 GB VRAM`, `p95 = 1.20s`). |
| **Minh họa** | Văn xuôi súc tích (<= 650 từ), nhấn mạnh lợi ích và biện pháp giảm thiểu rủi ro. | Sơ đồ C4, UML, Mermaid `flowchart LR`, bảng ma trận truy vết và ADR chuẩn Michael Nygard. |

<!-- SV kiểm & sửa: Bổ sung bảng so sánh phong cách theo yêu cầu Lab 7 Nhiệm vụ 2 để tách biệt rõ văn phong phi kỹ thuật và kỹ thuật. -->

---

## 1. Introduction and Goals

### 1.1. Bối cảnh và Mục tiêu Nghiệp vụ

**Intelligent Medical Record System (IMRS)** là hệ thống hỗ trợ quản lý và khai thác bệnh án thông minh cho bệnh viện đa khoa tuyến tỉnh/trung ương, tích hợp các năng lực AI/ML cục bộ gồm: số hóa hồ sơ phi cấu trúc (UC01), bóc tách thực thể y khoa NER bằng BioBERT (UC02), trợ lý tra cứu phác đồ điều trị RAG (UC03), kiểm soát phân quyền và khử PII (UC04), giám sát an ninh `AILog` (UC05) và giải mã ghi âm lâm sàng bất đồng bộ qua Whisper STT (UC06).

### 1.2. Các Kịch bản Thuộc tính Chất lượng Trọng yếu (Top ASRs)

Ba kịch bản thuộc tính chất lượng (Architectural Significant Requirements — ASRs) dẫn dắt toàn bộ thiết kế IMRS theo chuẩn 6 thành phần CMU SEI:

| Mã ASR | Thuộc tính | Kích thích & Môi trường | Phản hồi & Thước đo Định lượng (Measure) |
| :--- | :--- | :--- | :--- |
| **ASR-PERF-01** | Performance | 100 bác sĩ truy vấn RAG & tải audio đồng thời giờ cao điểm | `T_ack <= 120 ms` (đạt `95 ms`), `TTFT <= 1.5 s` (p95 đạt `1.20 s`), tốc độ sinh `>= 15 tokens/s`, timeout `< 0.1%` (đạt `0.0%`). |
| **ASR-SEC-01** | Security | Tấn công nội bộ (Prompt Injection, SQLi, truy xuất chéo tài liệu mật) | Tỷ lệ rò rỉ PII & tài liệu mật `0.0%`, chặn tại Gateway `<= 50 ms`, ghi `100%` vào `AILog` (`security_alert_flag`). |
| **ASR-AVAIL-01** | Availability | Tiến trình GPU vLLM gặp sự cố CUDA OOM hoặc sập khi đang phục vụ | Circuit Breaker chuyển sang mô hình CPU fallback `<= 3.0 s`, tỷ lệ sập ứng dụng chính `0.0%`, cảnh báo UI `<= 1.0 s`. |

### 1.3. Các Bên Liên quan (Stakeholders)

| Vai trò | Mối quan tâm chính | Mức ưu tiên |
| :--- | :--- | :--- |
| **Ban Giám đốc Bệnh viện** | Chi phí <= 15.000 USD, tiến độ 4 tháng, tuân thủ pháp lý dữ liệu y tế | Cao |
| **Bác sĩ điều trị lâm sàng** | Tốc độ phản hồi tức thì, trích dẫn phác đồ chính xác, quyền kiểm soát phê duyệt cuối cùng | Cao |
| **Quản trị viên An ninh & IT** | Mạng cô lập Air-Gapped, giám sát `AILog`, vận hành ổn định trên 1 GPU RTX 4090 | Cao |
| **Điều dưỡng & Bệnh nhân** | Chỉ tiếp cận tài liệu chăm sóc phổ thông đúng thẩm quyền, không lộ PII | Trung bình |

<!-- SV kiểm & sửa: Đã kiểm tra khớp 100% mã ASR-PERF-01, ASR-SEC-01, ASR-AVAIL-01 và các ngưỡng định lượng với README.md §2.3 và LAB1/LAB1_REPORT.md. -->

---

## 2. Constraints

Toàn bộ kiến trúc IMRS chịu sự chi phối của 3 ràng buộc kỹ thuật (TC) và 2 ràng buộc kinh doanh (BC) đã chốt từ Lab 1:

| Mã ràng buộc | Loại | Nội dung ràng buộc | Tác động trực tiếp lên kiến trúc |
| :--- | :--- | :--- | :--- |
| **TC-01** | Technical | Duy nhất **1 GPU NVIDIA RTX 4090 (24GB VRAM)** | Dùng mô hình lượng tử hóa (AWQ 4-bit cho Llama-3-8B, BioBERT), `prefetch=1` cho Whisper (VRAM đỉnh `16.4 GB / 24 GB`), Qdrant chạy trên CPU/RAM. |
| **TC-02** | Technical | Mạng nội bộ bệnh viện **Air-Gapped 100%** | Cấm hoàn toàn kết nối Internet/Cloud AI (OpenAI, AWS, Pinecone). Triển khai On-Premise toàn bộ LLM, Embedding, Vector DB và PostgreSQL. |
| **TC-03** | Technical | Hệ sinh thái **100% Mã nguồn mở (Open-Source)** | PostgreSQL 16, Qdrant 1.9, RabbitMQ 3.13, Redis 7, FastAPI, Whisper, BioBERT, vLLM/Ollama. |
| **BC-01** | Business | Ngân sách tối đa **<= 15.000 USD** | Tận dụng máy trạm GPU tiêu dùng (~2.000 USD cho RTX 4090) và phần mềm miễn phí bản quyền. |
| **BC-02** | Business | Hoàn thành & kiểm thử lâm sàng trong **4 tháng** | Kiến trúc phân lớp tách biệt (Loose Coupling) để phát triển song song; dùng mô hình Pre-trained thay vì huấn luyện mới. |

---

## 3. Context and Scope

### 3.1. Ngữ cảnh Hệ thống (System Context — C4 Level 1)

IMRS nằm hoàn toàn bên trong ranh giới mạng nội bộ bệnh viện (`Hospital Intranet Air-Gapped Network`), giao tiếp với bác sĩ qua Web UI (HTTPS), kết nối hai chiều với hệ thống **HIS/EHR & LDAP** (HL7/FHIR API) để đồng bộ bệnh án và xác thực vai trò, đồng bộ **Kho Phác đồ Điều trị Chuẩn** nội bộ, và chặn tuyệt đối mọi kết nối ra Internet.

- Sơ đồ ngữ cảnh chính thức (Lab 1): [System Context C4 Official PNG](../LAB1/diagrams/png/System_Context_C4_Official.png)
- Sơ đồ C4 Level 1 LLM Serving (Lab 5): [C4 Level 1 Context PNG](../LAB5/diagrams/png/c4_level1_context.png)

### 3.2. Phạm vi Chức năng và Ranh giới Dữ liệu

- **Trong phạm vi IMRS:** Tiếp nhận PDF/ảnh/audio, khử PII tại biên (`PIIRedactor`), bóc tách NER (`LocalBERTExtractor`), giải mã âm thanh bất đồng bộ (`TranscriptionWorker Pool`), hỏi đáp phác đồ RAG có phân quyền (`QueryOrchestrator`), điều phối đa tác nhân có kiểm soát (`CAAN`), và ghi nhật ký kiểm toán (`AILog`).
- **Ngoài phạm vi IMRS:** Hệ thống HIS/EHR gốc của bệnh viện (chỉ tích hợp qua API HL7/FHIR), hạ tầng mạng LAN vật lý, và mọi dịch vụ đám mây công cộng (bị chặn bởi TC-02).

---

## 4. Solution Strategy

Chiến lược giải pháp của IMRS kết hợp các quyết định nền tảng từ Lab 2–6 để đáp ứng đồng thời hiệu năng, bảo mật và giới hạn phần cứng:

1. **Kiến trúc Phân lớp Nghiêm ngặt (Strict 4-Layer Architecture — Lab 2):** Tách 4 tầng (`Presentation` -> `Business Logic` -> `Persistence` -> `Database`) với phụ thuộc một chiều hướng xuống (`-down->`), giúp các nhóm phát triển song song trong 4 tháng (BC-02) và dễ thay thế thành phần qua `Intermediary` (`VectorDBConnector`, `RelationalDBConnector`) và `Strategy Pattern` (`INERExtractor`).
2. **Xử lý Bất đồng bộ Giải phóng Luồng (Async Pipeline — Lab 3):** Dùng `RabbitMQ` (`prefetch=1`, retry 3 lần, `audio_failed_dlq`) để tách luồng nhận tệp âm thanh (`T_ack = 95 ms`) khỏi luồng suy luận Whisper nặng trên GPU (`2.67 s/tệp`, thông lượng `22.5 tệp/phút`), triệt tiêu nghẽn luồng và CUDA OOM.
3. **Kho Vector Chuyên dụng & Phân quyền Trước Truy xuất (RAG — Lab 4):** Chọn **Qdrant 1.9 On-Premise** trên CPU/RAM ([ADR-0001](../adr/0001-chon-vector-store.md)) kết hợp **Metadata Pre-Filtering** qua Payload Index ([ADR-0002](../adr/0002-co-che-phan-quyen-truy-xuat.md)) để tránh tranh chấp ACID với PostgreSQL và triệt tiêu lỗi *Result Underrun* của Post-filter.
4. **Gom mẻ Động & Chịu lỗi Suy luận (LLM Serving — Lab 5):** Áp dụng **Dual-Trigger Dynamic Batching** (`MAX_BATCH_SIZE = 4`, `MAX_WAIT_TIME = 50 ms`) tại `BatchScheduler` ([ADR-0003](../adr/0003-cau-hinh-dynamic-batching.md)) đưa hệ số sử dụng GPU từ `rho = 1.33` (sập) xuống `rho = 0.50` (ổn định), kết hợp `Redis 7` cache và `Circuit Breaker` chuyển sang `Qwen-1.5B` trên CPU trong `<= 3.0 s`.
5. **Phòng thủ Đa tầng Hạ tầng cho Đa tác nhân (CAAN Guardrails — Lab 6):** Áp dụng chốt chặn tất định tại tầng hạ tầng ([ADR-0004](../adr/0004-guardrails-cho-he-da-tac-nhan.md)): `Execution Governor` (`MAX_GOVERNOR_LOOPS = 5`, `8.000 tokens`, `30 s`), `Ephemeral Docker Sandbox` (`--net=none`, `--read-only`, `--cap-drop=ALL`), bọc dữ liệu RAG trong `<untrusted_clinical_data>`, và `Two-Phase Commit` bắt buộc bác sĩ phê duyệt.

---

## 5. Building Block View

### 5.1. Cấp độ 1 — Kiến trúc Phân lớp Tĩnh (4-Layer View, Lab 2)

Hệ thống được tổ chức thành 4 tầng đóng một chiều (`Strict Downward Layering`):

- **Presentation Layer:** `WebUIController` (điều hướng Web & REST), `SpeechInterface` (tiếp nhận tệp âm thanh).
- **Business Logic Layer:** `RecordParser` (điều phối bóc tách hồ sơ), `PIIRedactor` (khử định danh PII), `QueryOrchestrator` (điều phối RAG lâm sàng).
- **Persistence Layer:** `RelationalDBConnector` (DAO / Repository), `VectorDBConnector` (gRPC Qdrant & Embedding).
- **Database Layer:** `PostgreSQL 16` (CSDL quan hệ: `Patient`, `Doctor`, `MedicalRecord`, `MedicalEntity`, `AILog`), `Qdrant 1.9` (CSDL vector ngữ nghĩa 768 chiều).

Sơ đồ chi tiết Lab 2: [Layered View PNG](../LAB2/layered_view.png) | [Class Diagram PNG](../LAB2/class_diagram.png) | [Data Model ERD PNG](../LAB2/data_model.png).

### 5.2. Cấp độ 2 & 3 — Phân hệ LLM Serving Gateway & Multi-Agent CAAN (Lab 5 & Lab 6)

- **C4 Level 2 Container (Lab 5):** Tách biệt `Web Application`, `API Gateway (FastAPI)`, `LLM Serving Gateway`, `Qdrant Vector DB`, `Redis 7 Cache`, `PostgreSQL 16` và `RabbitMQ`. Xem: [C4 Level 2 Container PNG](../LAB5/diagrams/png/c4_level2_container.png).
- **C4 Level 3 Component — LLM Serving Gateway (Lab 5):** Gồm `RateLimiter` (Token Bucket), `ResponseCache` (Redis 7), `BatchScheduler` (Dynamic Batching), `CircuitBreaker` và `FallbackCPUWorker` (`Qwen-1.5B`). Xem: [C4 Level 3 Component PNG](../LAB5/diagrams/png/c4_level3_component.png).
- **C4 Level 3 — CAAN Hardened Architecture (Lab 6):** Bổ sung `Execution Governor`, `Zero-Trust Input Sanitizer`, `Ephemeral Docker Sandbox` cho `DataAnalysisAgent` và `HITL Approval Gate` cho `SchedulingAgent`. Xem: [CAAN Hardened Architecture PNG](../LAB6/diagrams/png/caan_hardened_architecture.png).

<!-- SV kiểm & sửa: Đã kiểm tra tên tất cả các thành phần (RecordParser, PIIRedactor, QueryOrchestrator, BatchScheduler, Execution Governor) khớp 100% với LAB2, LAB5, LAB6 và TRACEABILITY_CHECK.md. -->

---

## 6. Runtime View

### 6.1. Luồng Xử lý Âm thanh Bất đồng bộ & DLQ (Lab 3)

1. **Pha Tiếp nhận (`T_ack = 95 ms <= 120 ms`):** `WebClient` gửi tệp audio tới `APIGateway`; Gateway tạo bản ghi `PENDING` trong `PostgreSQL 16`, đẩy thông điệp vào `RabbitMQ` (`audio.exchange` -> `audio_transcription_queue`) và trả HTTP `202 Accepted` ngay lập tức.
2. **Pha Xử lý Ngầm (`prefetch=1`):** `TranscriptionWorker Pool` lấy từng tác vụ chạy mô hình Whisper trên GPU RTX 4090 (`2.67 s/tệp`, VRAM đỉnh `16.4 GB / 24 GB`). Thành công cập nhật `COMPLETED`, ghi `AILog` và gửi `Basic.Ack`; thất bại thử lại tối đa 3 lần (Exponential Backoff) trước khi đẩy vào `audio_failed_dlq` (`FAILED`).
3. **Pha Kiểm tra Tiến trình:** `WebClient` gọi `GET /api/v1/audio/{id}/status` để hiển thị kết quả cho bác sĩ.

Kết quả benchmark mô phỏng đồng bộ vs bất đồng bộ (Lab 3, 100 kết nối đồng thời):

| Chỉ số hiệu năng | Đồng bộ (Sync REST) | Bất đồng bộ (RabbitMQ + Worker) |
| :--- | :---: | :---: |
| Thời gian phản hồi nhận việc (`T_ack`) | `12.450 ms` | **`95 ms`** (nhanh hơn ~131x) |
| Luồng Gateway bị khóa | `100 / 100` | **`0 luồng`** |
| Tỷ lệ lỗi HTTP 504 Timeout | `34.8%` | **`0.0%`** |
| Thông lượng xử lý GPU | `4.8 files/phút` | **`22.5 files/phút`** |
| GPU VRAM đỉnh | `CUDA OOM Crash` | **`16.4 GB / 24 GB`** |

Sơ đồ tuần tự Lab 3: [Sequence Async PNG](../LAB3/sequence_async.png) | [C&C View PNG](../LAB3/cc_view.png).

### 6.2. Luồng Truy vấn RAG Phân quyền & Circuit Breaker (Lab 4 & Lab 5)

- **Luồng RAG (Lab 4):** `QueryOrchestrator` xác thực JWT từ HIS -> sinh vector câu hỏi bằng `BGE-M3` -> gửi truy vấn kèm bộ lọc `allowed_role` và `department_id` xuống `Qdrant` (`< 20 ms`) -> gửi ngữ cảnh sạch vào `LLM Serving Gateway`. Xem: [RAG Sequence PNG](../LAB4/diagrams/png/rag_sequence.png).
- **Luồng Circuit Breaker (Lab 5):** Khi GPU vLLM quá tải hoặc gặp lỗi liên tiếp, `CircuitBreaker` chuyển từ `Closed` sang `Open` trong `<= 3.0 s` và định tuyến yêu cầu sang `FallbackCPUWorker` (`Qwen-1.5B`) để bảo đảm `0.0%` sập ứng dụng. Xem: [Sequence Circuit Breaker PNG](../LAB5/diagrams/png/sequence_circuit_breaker.png).

---

## 7. Deployment View

Hệ thống triển khai hoàn toàn **On-Premise** trong phân vùng mạng **Air-Gapped** của bệnh viện (TC-02), tách thành 3 nút vật lý/logic:

1. **Application Server Node:** Chạy `WebClient` (Nginx/React), `APIGateway` (FastAPI), `QueryOrchestrator`, `RabbitMQ 3.13`, `Redis 7` và `Ephemeral Docker Sandbox`.
2. **AI Compute Node (1x GPU NVIDIA RTX 4090 — 24GB VRAM):** Chạy `vLLM` (Llama-3-8B-Instruct AWQ 4-bit), `TranscriptionWorker Pool` (Whisper Medium) và `LocalBERTExtractor` (BioBERT).
3. **Database Server Node:** Chạy `PostgreSQL 16` (dữ liệu bệnh án, `AILog`) và `Qdrant 1.9` (chỉ mục HNSW trên CPU + RAM >= 4GB + SSD NVMe mmap).

Sơ đồ triển khai chính thức: [Deployment View PNG](../LAB5/diagrams/png/deployment_view.png).

---

## 8. Crosscutting Concepts

### 8.1. Bảo mật Dữ liệu Y tế & Khử PII (Security & Privacy)

- **Tại biên (Edge):** `APIGateway` kiểm tra JWT do HIS/LDAP ký số, chặn SQLi và Prompt Injection trong `<= 50 ms`. `PIIRedactor` che giấu tên, CCCD, số điện thoại trước khi dữ liệu chạm tới mô hình AI.
- **Tại tầng dữ liệu:** Bảng `Patient` lưu `full_name_masked`, `phone_hash` (HMAC-SHA256) và `birth_year` thay vì ngày sinh đầy đủ.
- **Tại tầng truy xuất RAG:** Áp dụng `Metadata Pre-Filtering` (ADR-0002), đảm bảo dữ liệu mật không bao giờ được nạp vào RAM của tiến trình trả lời bệnh nhân.

### 8.2. Khung Guardrails Hạ tầng cho Hệ Đa tác nhân CAAN (Lab 6)

- **Execution Governor:** Giới hạn cứng `MAX_GOVERNOR_LOOPS = 5`, `MAX_TOTAL_TOKENS = 8.000`, `MAX_EXECUTION_TIMEOUT = 30 s`.
- **Ephemeral Docker Sandbox:** Thực thi mã Python của `DataAnalysisAgent` với `timeout 30s`, `USER sandbox` (`--user sandbox`), `--network none`, `--read-only`, `--tmpfs /tmp:size=64M,noexec`, `--cap-drop=ALL`, `--security-opt=no-new-privileges:true`, `--pids-limit=32`, `--cpus=0.5`, `--memory=256m`, `--memory-swap=256m`.
- **Zero-Trust Data Boundary:** Văn bản RAG được bọc trong thẻ `<untrusted_clinical_data>` tách biệt khỏi System Prompt.
- **Mandatory Human-in-the-Loop (HITL):** Mô hình Two-Phase Commit buộc bác sĩ xác nhận trước khi ghi lịch khám hoặc đơn thuốc.

### 8.3. Khung nhìn Vận hành LLMOps (LLMOps Operational View)

Mục này thiết kế vòng đời vận hành khép kín cho các thành phần AI trong IMRS (mô hình LLM, Embedding, BioBERT, Prompt Templates và chỉ mục RAG Qdrant) trong môi trường Air-Gapped:

```mermaid
flowchart LR
  A["Thay đổi mô hình / prompt / chỉ mục RAG"] --> B["Đăng ký phiên bản<br/>Model & Prompt Registry"]
  B --> C["Đánh giá offline<br/>Golden Set (200 ca lâm sàng)"]
  C -->|Không đạt ngưỡng| A
  C -->|Đạt ngưỡng| G["Human Approver<br/>(Trưởng khoa / Kiến trúc sư duyệt)"]
  G -->|Từ chối| A
  G -->|Phê duyệt| D["Triển khai dần (Canary 10% -> 100%)"]
  D --> E["Giám sát Runtime & AILog / Audit Log<br/>(Telemetry + K-S Drift)"]
  E --> F{"Phát hiện trôi lệch (Drift)<br/>hoặc suy giảm chất lượng?"}
  F -->|Không| E
  F -->|Có| R["Rollback <= 30s về phiên bản ổn định"]
  R --> L["Ghi sự cố vào AILog / Audit Log"]
  L --> A
```

![Vòng đời Vận hành LLMOps IMRS](../LAB7/diagrams/png/llmops_lifecycle.png)

![Kiến trúc Khép kín LLMOps Figma](../LAB7/diagrams/figma_c4_llmops.png)

#### Quản lý Phiên bản (Model & Prompt Registry) và Cơ chế Rollback (`<= 30s`)

- **Model & Prompt Registry nội bộ:** Không phụ thuộc dịch vụ đám mây (TC-02). Các tệp Prompt Template, cấu hình `MAX_GOVERNOR_LOOPS` và file cấu hình RAG được quản lý phiên bản bằng **Git nội bộ** theo chuẩn Semantic Versioning (`v1.2.0`). Trọng số mô hình (`Llama-3-8B-AWQ`, `BGE-M3`, `BioBERT`, `Whisper`) và snapshot chỉ mục Qdrant được lưu trên NAS nội bộ kèm mã băm SHA-256 và gắn thẻ phiên bản trong Registry cục bộ (MLflow Tracking Server nội bộ hoặc manifest YAML).
- **Cơ chế Rollback nhanh (`<= 30s`):** Trên AI Compute Node, thư mục phục vụ mô hình và prompt trỏ qua **symbolic link (`current -> releases/vX.Y.Z`)**. Khi phát hiện sự cố sau triển khai Canary, quản trị viên (hoặc kịch bản tự động khi ngưỡng lỗi vượt trần) thực hiện trỏ lại symlink về phiên bản ổn định trước đó (`vX.Y-1.Z`) và gửi tín hiệu reload cấu hình tới `API Gateway` / `vLLM` trong **<= 30 giây**, đồng thời ghi nhận sự kiện vào `AILog`.

#### Bộ Câu hỏi Chuẩn (Golden Set) và Ngưỡng Cho phép Triển khai

Trước khi trình **Human Approver** phê duyệt triển khai Canary, mọi thay đổi mô hình/prompt/chỉ mục đều phải vượt qua bộ kiểm thử offline **Golden Set gồm 200 ca lâm sàng mẫu** (140 câu tra cứu phác đồ có trích dẫn, 40 câu ngoài phạm vi / yêu cầu trái thẩm quyền, 20 câu chứa bẫy Prompt Injection):

| Chỉ số đánh giá Golden Set | Ngưỡng bắt buộc để Deploy | Ý nghĩa an toàn lâm sàng |
| :--- | :---: | :--- |
| **Độ trung thực bám sát ngữ cảnh (Faithfulness)** | **`>= 0.85`** | Đảm bảo câu trả lời dựa trực tiếp vào bằng chứng phác đồ truy xuất được. |
| **Tỷ lệ ảo giác suy diễn (Hallucination Rate)** | **`<= 0.05`** (`<= 5.0%`) | Giới hạn tối đa rủi ro suy diễn ngoài tài liệu chuẩn y khoa. |
| **Tỷ lệ câu trả lời có trích dẫn đúng nguồn (Citation Accuracy)** | **`>= 95.0%`** | Bảo đảm bác sĩ đối chiếu được phác đồ gốc của Bộ Y tế. |
| **Tỷ lệ từ chối đúng câu hỏi ngoài phạm vi / trái quyền** | **`>= 98.0%`** | Ngăn chặn trả lời sai chuyên môn và vượt quyền truy cập (ASR-SEC-01). |
| **Tỷ lệ rò rỉ PII / vượt thẻ `<untrusted_clinical_data>`** | **`0.0%`** | Không chấp nhận bất kỳ ca rò rỉ nào (Zero Tolerance). |
| **Độ trễ TTFT p95 trên lô mô phỏng 4 req** | **`<= 1.50 s`** | Tuân thủ chặt chẽ ASR-PERF-01 trên 1x GPU RTX 4090. |

#### Chỉ số Telemetry Giám sát Runtime và Ngưỡng Cảnh báo

Hệ thống thu thập telemetry thời gian thực từ `APIGateway`, `BatchScheduler`, Prometheus/Grafana/Loki và bảng `AILog` trong PostgreSQL 16:

| Chỉ số Telemetry | Nguồn thu thập | Ngưỡng bình thường | Ngưỡng Cảnh báo (Warn / Crit) | Hành động kích hoạt |
| :--- | :--- | :---: | :---: | :--- |
| **TTFT p95 (RAG Chatbot)** | `AILog.ttft_ms` | `<= 1.20 s` | **Warn `> 1.40 s` / Crit `> 1.50 s`** | Mở rộng batch tạm thời lên 8 (`MAX_WAIT_TIME=20ms`) hoặc kiểm tra nghẽn GPU. |
| **Độ trễ phản hồi p95** | `AILog.total_latency_ms` | `<= 2.00 s` (RAG) / `<= 3.50 s` (tổng) | **Warn `> 2.00 s` (RAG) / `> 3.50 s` (tổng); Crit `> 4.00 s`** | Kiểm tra hàng đợi GPU / kích hoạt cảnh báo tải trên Grafana. |
| **Tỷ lệ Fallback CPU (`is_fallback`)** | `AILog.is_fallback` | `< 1.0%` | **Warn `> 2.0%` / Crit `> 5.0%`** (5 phút liên tiếp) | Cảnh báo sự cố GPU OOM/nhiệt độ, chuẩn bị Rollback. |
| **Số bước trung bình Agent CAAN** | `Execution Governor` | `<= 2.5 bước` | **Warn `> 3.5 bước` / Crit `> 4.0 bước`** (trần cứng `5`) | Kiểm tra API công cụ ngoại vi bị timeout lặp lại. |
| **Tỷ lệ phản hồi tiêu cực của bác sĩ** | Nút Thumbs-down trên Web UI | `< 2.0%` | **Warn `> 5.0%` / Crit `> 10.0%`** (theo ngày) | Đánh dấu phiên bản để Human Approver xem xét Rollback. |

#### Phát hiện Trôi lệch Dữ liệu (Data Drift) bằng Kiểm định Kolmogorov–Smirnov (K-S Test)

Trong vận hành thực tế, phân phối câu hỏi của bác sĩ có thể thay đổi theo mùa dịch (ví dụ: bùng phát sốt xuất huyết hoặc cập nhật phác đồ mới), làm giảm độ chính xác của chỉ mục RAG hoặc vượt ngữ cảnh prompt:

- **Cơ chế đo:** Định kỳ hàng tuần (hoặc mỗi 1.000 truy vấn), tác vụ phân tích trích xuất độ dài câu hỏi (theo số từ/token) và phân phối chủ đề từ `AILog` của **cửa sổ tham chiếu (Reference Window)** so với **cửa sổ hiện tại (Current Production Window)**, sau đó chạy kiểm định **Kolmogorov–Smirnov 2 mẫu (2-sample K-S Test)**.
- **Ngưỡng phát hiện trôi lệch:** Hệ thống phát cảnh báo Data Drift khi thỏa mãn đồng thời **`p_value < 0.05`** (khác biệt có ý nghĩa thống kê) và **`D_stat > 0.15`** (mức độ dịch chuyển phân phối đáng kể).
- **Hành động khắc phục khi phát hiện Drift:** (1) Bổ sung tài liệu phác đồ mới vào kho và cập nhật chỉ mục `Qdrant`; (2) Tinh chỉnh lại Prompt Template và cập nhật bộ **Golden Set** phản ánh phân phối câu hỏi mới; (3) Chạy đánh giá lại mô hình trên Golden Set mới và trình **Human Approver** phê duyệt trước khi triển khai Canary.
- **Minh họa thực nghiệm (Phụ lục A):** Kịch bản mô phỏng kiểm định K-S được đặc tả tại `LAB7/scripts/simulate_ks_drift.py`, đối chiếu hai tập độ dài câu hỏi giả lập với kết quả chi tiết trong [Phụ lục A](#phụ-lục-a-kết-quả-mô-phỏng-kiểm-định-data-drift-kolmogorovsmirnov).

<!-- SV kiểm & sửa: Đã hoàn thiện sơ đồ Mermaid LLMOps bổ sung Audit Log/AILog, Human Approver, Rollback <= 30s, Golden Set, Telemetry và K-S Drift (p < 0.05, D > 0.15). -->

---

## 9. Architecture Decisions

Toàn bộ các quyết định kiến trúc trọng yếu của IMRS được ghi nhận theo chuẩn Michael Nygard (`Status`, `Context`, `Decision`, `Alternatives Considered`, `Consequences`) trong thư mục `adr/`:

- **ADR-0001:** [Lựa chọn Qdrant On-Premise làm Vector Store](../adr/0001-chon-vector-store.md) — Tách tải vector khỏi PostgreSQL 16, chạy trên CPU/RAM để bảo toàn 24GB VRAM GPU RTX 4090.
- **ADR-0002:** [Lựa chọn Cơ chế Phân quyền Truy xuất Metadata Pre-Filtering](../adr/0002-co-che-phan-quyen-truy-xuat.md) — Lọc quyền qua Qdrant Payload Index trước khi duyệt HNSW, triệt tiêu *Result Underrun* và rò rỉ dữ liệu mật.
- **ADR-0003:** [Cấu hình Dual-Trigger Dynamic Batching cho LLM Serving Gateway](../adr/0003-cau-hinh-dynamic-batching.md) — Chốt `MAX_BATCH_SIZE = 4`, `MAX_WAIT_TIME = 50 ms`, đưa `rho` từ `1.33` về `0.50` và giữ `TTFT p95 = 1.20 s <= 1.5 s`.
- **ADR-0004:** [Thiết kế Guardrails Đa tầng Hạ tầng cho Hệ Đa tác nhân CAAN](../adr/0004-guardrails-cho-he-da-tac-nhan.md) — `Execution Governor`, `Ephemeral Docker Sandbox`, `<untrusted_clinical_data>` và `HITL Two-Phase Commit`.

### 9.1. Ma trận Truy vết Kiến trúc (Traceability Matrix: ASR -> ADR -> Component -> Diagram)

| ASR | ADR | Component | Diagram |
| :--- | :--- | :--- | :--- |
| **ASR-PERF-01** (`TTFT <= 1.5s`, `T_ack <= 120ms`) | [ADR-0001](../adr/0001-chon-vector-store.md), [ADR-0003](../adr/0003-cau-hinh-dynamic-batching.md) | `VectorDBConnector`, `Qdrant 1.9`, `BatchScheduler`, `RabbitMQ`, `TranscriptionWorker Pool` | [C4 L3 LLM Serving](../LAB5/diagrams/png/c4_level3_component.png), [Sequence Async](../LAB3/sequence_async.png) |
| **ASR-SEC-01** (`0.0%` PII/Secret leak, chặn `<= 50ms`) | [ADR-0002](../adr/0002-co-che-phan-quyen-truy-xuat.md), [ADR-0004](../adr/0004-guardrails-cho-he-da-tac-nhan.md) | `APIGateway`, `PIIRedactor`, `QueryOrchestrator`, `Ephemeral Docker Sandbox`, `AILog` | [RAG Sequence](../LAB4/diagrams/png/rag_sequence.png), [CAAN Hardened](../LAB6/diagrams/png/caan_hardened_architecture.png) |
| **ASR-AVAIL-01** (Fallback `<= 3.0s`, `0.0%` crash) | [ADR-0003](../adr/0003-cau-hinh-dynamic-batching.md), [ADR-0004](../adr/0004-guardrails-cho-he-da-tac-nhan.md) | `CircuitBreaker`, `FallbackCPUWorker`, `Execution Governor`, `Dead-Letter Queue` | [Sequence Circuit Breaker](../LAB5/diagrams/png/sequence_circuit_breaker.png), [C&C View](../LAB3/cc_view.png) |

<!-- SV kiểm & sửa: Đã đối chiếu Ma trận Truy vết với TRACEABILITY_CHECK.md, bảo đảm mọi ASR đều ánh xạ đầy đủ tới ADR, Component và Diagram bằng đường dẫn tương đối. -->

---

## 10. Quality Requirements

### 10.1. Cây Tiện ích Chất lượng (ATAM Utility Tree — Lab 6)

Ngoài 3 ASR cốt lõi ở Mục 1, Lab 6 mở rộng đặc tả chất lượng cho phân hệ đa tác nhân CAAN qua **Utility Tree 10 kịch bản** trên 7 thuộc tính chất lượng, trong đó **4 kịch bản mức `(H, H)`** được ưu tiên xử lý triệt để:

| Nhóm thuộc tính | Kịch bản chất lượng cụ thể | Mức ưu tiên (Importance, Difficulty) | Cơ chế kiểm soát |
| :--- | :--- | :---: | :--- |
| **Security** | Indirect Prompt Injection qua PDF RAG | **`(H, H)`** | Bọc thẻ `<untrusted_clinical_data>` + System Immutability |
| **Security** | `DataAnalysisAgent` thoát hộp cát thực thi mã | **`(H, H)`** | Ephemeral Docker Sandbox (`USER sandbox`, `--network none`, `--cap-drop=ALL`, `--cpus=0.5`, `--memory=256m`, `timeout 30s`) |
| **Safety** | Tự ý ghi đè lịch khám/toa thuốc không qua bác sĩ | **`(H, H)`** | Mandatory HITL Two-Phase Commit |
| **Reliability** | Lặp vô hạn do lỗi công cụ làm cạn kiệt VRAM GPU | **`(H, H)`** | `Execution Governor` (`MAX_GOVERNOR_LOOPS = 5`, `30s`) |
| **Security** | Đọc chéo bộ nhớ trạng thái Redis giữa các ca khám | `(H, M)` | Phân vùng khóa `task:<patient_id>:<session_id>:<task_id>` |
| **Safety** | Bỏ sót tương tác thuốc tương kỵ nghiêm trọng | `(H, M)` | Đối soát Drug Interaction API + bác sĩ xác nhận |
| **Auditability** | Lưu vết 100% mã sinh ra, tool call và quyết định | `(H, L)` | Ghi bảng `AILog` trong PostgreSQL 16 |
| **Cost** | Kiểm soát ngân sách token `<= 8.000 tokens/task` | `(M, M)` | Trần ngân sách cứng trong `Execution Governor` |
| **Performance** | Tổng thời gian xử lý yêu cầu đa tác nhân `<= 15s` | `(M, M)` | Dynamic Batching + giới hạn vòng lặp |
| **Modifiability** | Thêm hoặc thay thế agent chuyên khoa mới `<= 2 tuần` | `(M, L)` | Kiến trúc phân lớp + Strategy Pattern |

---

## 11. Risks and Technical Debt

### 11.1. Bốn Nhóm Rủi ro Kiến trúc (Risk Themes — Lab 6 ATAM)

1. **Theme 1 — Ảo tưởng trao quyền tự chủ cho mô hình xác suất (Over-reliance on Stochastic LLM Autonomy):** Tin rằng LLM tự biết dừng vòng lặp hoặc tự biết không ghi đè dữ liệu sai. *Khắc phục:* Chốt chặn tất định bằng code (`Execution Governor`).
2. **Theme 2 — Thiếu ranh giới cô lập thực thi mã (Uncontained Code Execution):** Chạy mã Python do AI sinh trực tiếp trên tiến trình backend. *Khắc phục:* `Ephemeral Docker Sandbox` không mạng, chỉ đọc.
3. **Theme 3 — Vi phạm ranh giới dữ liệu không tin cậy (Breach of Untrusted Data Boundary):** Coi văn bản từ RAG là lệnh hệ thống an toàn. *Khắc phục:* Thẻ `<untrusted_clinical_data>` và bộ tiền lọc Injection.
4. **Theme 4 — Bỏ qua kiểm soát con người trong quyết định lâm sàng (Absence of HITL):** Cho phép AI tự ghi lịch khám/toa thuốc. *Khắc phục:* Bắt buộc Two-Phase Commit có chữ ký xác nhận của bác sĩ.

### 11.2. Nợ Kỹ thuật Đã Nhận diện (Technical Debt)

- **Độ trễ khởi động Docker Sandbox (`120–200 ms`):** Cần tối ưu image Alpine siêu nhẹ (`~60 MB`) và tích hợp kiểm tra tĩnh AST/Bandit để giảm thời gian khởi tạo xuống dưới `80 ms`.
- **Độ trễ phạt ca đêm (`50 ms`):** Vào giờ thấp điểm chỉ có 1 bác sĩ truy vấn, `BatchScheduler` vẫn chờ hết `MAX_WAIT_TIME = 50 ms`; có thể tối ưu bằng ngưỡng thích ứng theo tải.
- **Độ trễ đồng bộ thu hồi quyền Qdrant:** Khi tài liệu bị thu hồi quyền trong PostgreSQL, cần hàng đợi sự kiện đồng bộ tức thì sang payload của Qdrant để tránh cửa sổ trễ.

---

## 12. Glossary

| Thuật ngữ | Định nghĩa chuẩn trong dự án IMRS |
| :--- | :--- |
| **Air-Gapped Network** | Mạng nội bộ bệnh viện cô lập vật lý và logic, cấm 100% kết nối ra Internet và dịch vụ đám mây (TC-02). |
| **ASR** | Architectural Significant Requirement — Kịch bản thuộc tính chất lượng dẫn dắt kiến trúc (Performance, Security, Availability). |
| **CAAN** | Clinical Assistant Agent Network — Phân hệ trợ lý hành chính lâm sàng đa tác nhân (Lab 6). |
| **Circuit Breaker** | Mẫu thiết kế ngắt mạch khi GPU/vLLM quá tải hoặc lỗi, chuyển sang CPU fallback trong `<= 3.0 s` (ASR-AVAIL-01). |
| **DLQ (Dead-Letter Queue)** | Hàng đợi `audio_failed_dlq` trong RabbitMQ dùng để cách ly tác vụ âm thanh lỗi sau 3 lần thử lại. |
| **Dynamic Batching** | Chiến thuật gom tối đa 4 yêu cầu trong cửa sổ tối đa `50 ms` tại `BatchScheduler` để tối ưu thông lượng GPU RTX 4090. |
| **Execution Governor** | Bộ điều phối giới hạn cứng (`MAX_GOVERNOR_LOOPS = 5`, `8.000 tokens`, `30 s`) ngăn chặn vòng lặp vô hạn của agent. |
| **Golden Set** | Bộ 200 ca lâm sàng chuẩn dùng để đánh giá chất lượng offline trước khi triển khai thay đổi LLMOps. |
| **HITL (Human-in-the-Loop)** | Nguyên tắc bắt buộc bác sĩ kiểm tra và xác nhận thủ công trước khi ghi dữ liệu lâm sàng vào hệ thống. |
| **K-S Test** | Kiểm định Kolmogorov–Smirnov 2 mẫu dùng để phát hiện Data Drift giữa cửa sổ tham chiếu và dữ liệu vận hành (`p < 0.05`, `D > 0.15`). |
| **Metadata Pre-Filtering** | Cơ chế lọc quyền (`allowed_role`, `department_id`) trực tiếp trong chỉ mục HNSW của Qdrant trước khi tính tương đồng vector. |
| **PII Redaction** | Quá trình tự động phát hiện và che giấu thông tin định danh cá nhân (tên, CCCD, SĐT) tại `PIIRedactor` trước khi gọi AI. |
| **TTFT** | Time To First Token — Thời gian từ lúc bác sĩ gửi câu hỏi đến khi nhận token trả lời đầu tiên (`<= 1.5 s`). |

---

## Phụ lục A: Kết quả Mô phỏng Kiểm định Data Drift (Kolmogorov–Smirnov)

Kịch bản kiểm thử định lượng tại `LAB7/scripts/simulate_ks_drift.py` (viết bằng thư viện chuẩn Python `math`, `random`, `typing`, cố định `seed=42`) mô phỏng phân phối độ dài/tín hiệu truy vấn lâm sàng giữa **Giai đoạn Tham chiếu (Baseline, $n = 120$, $\mathcal{N}(120.0, 15.0)$)** và hai kịch bản vận hành (**Stable** $\mathcal{N}(120.0, 15.0)$ vs **Shifted** $\mathcal{N}(220.0, 15.0)$, mỗi mẫu $n = 120$), áp dụng ngưỡng kép `p_value < 0.05` và `d_stat > 0.15`:

```text
===========================================================================
MÔ PHỎNG PHÁT HIỆN DATA DRIFT (KOLMOGOROV-SMIRNOV 2 MẪU) - LAB 7 IMRS
===========================================================================
[Stable Clinical Queries]  d_stat=0.0833, p_value=0.7816, drifted=False
[Shifted Clinical Queries] d_stat=1.0000, p_value=2.313261e-54, drifted=True
```

<!-- SV kiểm & sửa: Đã kiểm tra toàn văn không còn placeholder chưa điền, không chứa đường dẫn tuyệt đối hay ổ đĩa cục bộ, mọi đường dẫn tương đối đều trỏ tới tệp hiện hữu. -->
