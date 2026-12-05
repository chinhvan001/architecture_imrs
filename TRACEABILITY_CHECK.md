# MA TRẬN TRUY VẾT KIẾN TRÚC VÀ ÁNH XẠ KHUNG NHÌN (TRACEABILITY_CHECK.md)

**Dự án:** Intelligent Medical Record System (IMRS)  
**Tệp dự án mô hình hóa:** `LAB.asproj` (Bản hợp nhất dùng chung duy nhất)  
**Trạng thái đối soát:** `100% ĐÃ GÁN (0 DRIVER RỖNG - 0 VIEW RỖNG - 0 MAPPING LỖI)`  

---

## 1. TỔNG HỢP KHUNG NHÌN VÀ GÓC NHÌN (PERSPECTIVES)

Tài liệu xuất bản DOCX từ ArchitectureStudio yêu cầu đầy đủ các perspective để không bị cảnh báo *'No views exist for this perspective'*.

| STT | Tên Khung Nhìn (View Title) | Perspective | Tệp Mô Hình (.asview) | Số Phần Tử / Quan Hệ | Phạm Vi Lab |
| :---: | :--- | :---: | :--- | :---: | :---: |
| 1 | **System Context** | `Static` | [views/System Context.asview](views/System Context.asview) | 19 | Lab 1 |
| 2 | **Layered View** | `Static` | [views/Layered View.asview](views/Layered View.asview) | 20 | Lab 2 |
| 3 | **Class Diagram** | `Static` | [views/Class Diagram.asview](views/Class Diagram.asview) | 10 | Lab 2 |
| 4 | **Data Model** | `Static` | [views/Data Model.asview](views/Data Model.asview) | 11 | Lab 2 |
| 5 | **CC View** | `Dynamic` | [views/CC View.asview](views/CC View.asview) | 10 | Lab 3 |
| 6 | **Audio Upload Async Sequence** | `Dynamic` | [views/Sequence Async.asview](views/Sequence Async.asview) | 12 | Lab 3 |
| 7 | **Physical Deployment View** | `Physical` | [views/Physical View.asview](views/Physical View.asview) | 8 | Lab 1 & Lab 3 |

---

## 2. MA TRẬN ÁNH XẠ GIỮA CÁC KHUNG NHÌN (VIEW MAPPINGS)

Giải quyết triệt để cảnh báo *'No hierarchical mappings exist for this view'* và *'No non-hierarchical mappings exist for this view'*. Hiện có **13 Mappings chuẩn hóa**:

| STT | Kiểu Ánh Xạ | Phần Tử / View Nguồn (Source) | Phần Tử / View Đích (Target) | Thuyết Minh Kiến Trúc (Rationale) |
| :---: | :---: | :--- | :--- | :--- |
| 1 | `Hierarchy` | `IMRS` (System Context) | `Layered View` | Hệ thống IMRS cấp cao trong System Context được phân rã thành kiến trúc phân lớp 4 tầng chi tiết trong Layered View. |
| 2 | `Hierarchy` | `RecordParser` (Layered View) | `Class Diagram` | Module nghiệp vụ RecordParser trong Layered View được phân rã thành sơ đồ cấu trúc lớp chi tiết trong Class Diagram. |
| 3 | `Hierarchy` | `Database Layer` (Layered View) | `Data Model` | Tầng Database Layer trong Layered View được phân rã thành mô hình thực thể dữ liệu chi tiết trong Data Model. |
| 4 | `NonHierarchy` | `RecordParser` (Layered View) | `TranscriptionWorker Pool` (C&C View) | Thành phần nghiệp vụ tĩnh RecordParser được hiện thực hóa ở runtime bởi TranscriptionWorker Pool giải mã âm thanh Whisper. |
| 5 | `NonHierarchy` | `WebUIController` (Layered View) | `APIGateway` (C&C View) | Bộ điều hướng WebUIController tương ứng với cổng API Gateway tiếp nhận và điều phối HTTP request. |
| 6 | `NonHierarchy` | `PostgreSQL` (Layered View) | `Database (PostgreSQL 16)` (C&C View) | Hệ cơ sở dữ liệu quan hệ PostgreSQL tĩnh được triển khai tại runtime qua cổng kết nối SQL Connection Pool. |
| 7 | `NonHierarchy` | `TranscriptionWorker Pool` (C&C View) | `AI Compute Node (GPU RTX 4090)` (Physical Deployment View) | Tiến trình TranscriptionWorker chạy trực tiếp trên máy chủ AI Compute Node có 1 GPU RTX 4090 24GB VRAM (TC-01). |
| 8 | `NonHierarchy` | `APIGateway` (C&C View) | `Application Server Node` (Physical Deployment View) | API Gateway và RabbitMQ được triển khai trên máy chủ Application Server Node trong mạng nội bộ. |
| 9 | `NonHierarchy` | `Database (PostgreSQL 16)` (C&C View) | `Database Server Node` (Physical Deployment View) | Cơ sở dữ liệu PostgreSQL và Qdrant được triển khai trên máy chủ Database Server Node độc lập. |
| 10 | `NonHierarchy` | `APIGateway` (C&C View) | `API Gateway` (Sequence Async View) | Cấu phần APIGateway trong C&C View điều phối luồng tuần tự tiếp nhận tệp âm thanh và phản hồi HTTP 202 Accepted trong Sequence View. |
| 11 | `NonHierarchy` | `MessageQueue (RabbitMQ)` (C&C View) | `Audio Task Queue` (Sequence Async View) | Hàng đợi RabbitMQ trong C&C View thực thi bước đệm thông điệp bền vững và phân phối tác vụ cho worker trong Sequence View. |
| 12 | `NonHierarchy` | `TranscriptionWorker Pool` (C&C View) | `Transcription Worker` (Sequence Async View) | Worker Pool trong C&C View thực thi tiến trình giải mã âm thanh Whisper STT và cơ chế retry trong Sequence View. |
| 13 | `NonHierarchy` | `MessageQueue (RabbitMQ)` (C&C View) | `Dead-Letter Queue` (Sequence Async View) | Cơ chế Dead-Letter Exchange (DLX) của RabbitMQ trong C&C View hiện thực hóa hàng đợi cách ly Dead-Letter Queue trong Sequence View. |

---

## 3. MA TRẬN TRUY VẾT TOÀN DIỆN (TRACEABILITY MATRIX)

Giải quyết triệt để cảnh báo *'No assignments exist for this architectural driver'*. Mọi Driver đều được gán tối thiểu 2-6 cấu phần kiến trúc.

### Ca sử dụng (Functional Requirement / Use Case)

| Mã Driver | Tên Yêu Cầu / Ràng Buộc | Cấu Phần / Nhóm Gán | Khung Nhìn (View) | Perspective | Lý Giải Thiết Kế Kiến Trúc (Rationale) |
| :---: | :--- | :--- | :--- | :---: | :--- |
| **UC01** | Tải lên và số hóa bệnh án phi cấu trúc | `WebUIController` (Element) | Layered View | `Static` | WebUIController tiếp nhận tệp tải lên từ giao diện bác sĩ, kiểm tra tính hợp lệ của tệp PDF/ảnh đơn thuốc. |
| **UC01** | Tải lên và số hóa bệnh án phi cấu trúc | `APIGateway` (Element) | C&C View | `Dynamic` | APIGateway tiếp nhận yêu cầu tải lên tệp âm thanh, đẩy sự kiện vào RabbitMQ và phản hồi 202 Accepted tức thì. |
| **UC01** | Tải lên và số hóa bệnh án phi cấu trúc | `MessageQueue (RabbitMQ)` (Element) | C&C View | `Dynamic` | RabbitMQ lưu trữ tác vụ bóc tách tài liệu và âm thanh vào hàng đợi bền vững, bảo đảm không làm nghẽn luồng chính. |
| **UC02** | Tự động trích xuất thực thể y khoa (NER) | `RecordParser` (Element) | Layered View | `Static` | RecordParser điều phối quá trình bóc tách văn bản thô, gọi engine NER và xuất các thực thể lâm sàng. |
| **UC02** | Tự động trích xuất thực thể y khoa (NER) | `LocalBERTExtractor` (Element) | Class Diagram | `Static` | LocalBERTExtractor thực thi mô hình BioBERT cục bộ trên GPU 4090 để trích xuất tên bệnh, thuốc và liều dùng. |
| **UC02** | Tự động trích xuất thực thể y khoa (NER) | `MedicalEntities` (Element) | Class Diagram | `Static` | MedicalEntities lưu trữ danh sách thực thể bóc tách kèm điểm tin cậy phục vụ đối soát lâm sàng. |
| **UC03** | Tra cứu phác đồ điều trị bằng AI (RAG) | `QueryOrchestrator` (Element) | Layered View | `Static` | QueryOrchestrator điều phối toàn bộ quy trình RAG: vector hóa câu hỏi, tìm kiếm tương đồng và gọi LLM sinh phản hồi. |
| **UC03** | Tra cứu phác đồ điều trị bằng AI (RAG) | `VectorDBConnector` (Element) | Layered View | `Static` | VectorDBConnector thực hiện truy vấn cosine similarity và lọc metadata phác đồ theo thẩm quyền bác sĩ. |
| **UC03** | Tra cứu phác đồ điều trị bằng AI (RAG) | `Qdrant` (Element) | Layered View | `Static` | Qdrant lưu trữ 5.000 vector nhúng phác đồ chuẩn phục vụ tra cứu ngữ nghĩa thời gian thực. |
| **UC04** | Phân quyền và kiểm soát truy cập hồ sơ | `PIIRedactor` (Element) | Layered View | `Static` | PIIRedactor quét và lọc bỏ các thông tin nhân thân nhạy cảm ngoài thẩm quyền trước khi dữ liệu được hiển thị. |
| **UC04** | Phân quyền và kiểm soát truy cập hồ sơ | `Hệ thống HIS / EHR & Định danh` (Element) | System Context | `Static` | Hệ thống HIS/LDAP thực hiện xác thực SSO và cung cấp ma trận phân quyền theo chức danh bác sĩ. |
| **UC05** | Giám sát an ninh và ghi log kiểm toán | `AILog` (Element) | Data Model | `Static` | Thực thể AILog ghi vết 100% truy vấn AI, token, độ trễ và các cờ cảnh báo an ninh security_alert_flag. |
| **UC05** | Giám sát an ninh và ghi log kiểm toán | `APIGateway` (Element) | C&C View | `Dynamic` | APIGateway kiểm tra chữ ký truy vấn, bắt giữ các mẫu SQLi/Prompt Injection và ghi nhận vào log an ninh. |
| **UC06** | Xử lý bất đồng bộ lời dặn ghi âm lâm sàng (Whisper STT) | `WebClient` (Element) | C&C View | `Dynamic` | WebClient cho phép bác sĩ ghi âm và tải tệp âm thanh lời dặn lâm sàng lên hệ thống qua kết nối HTTPS/REST. |
| **UC06** | Xử lý bất đồng bộ lời dặn ghi âm lâm sàng (Whisper STT) | `APIGateway` (Element) | C&C View | `Dynamic` | APIGateway tiếp nhận tệp âm thanh, thẩm định token, đẩy sự kiện vào RabbitMQ và phản hồi HTTP 202 Accepted tức thì cho bác sĩ trong < 120ms. |
| **UC06** | Xử lý bất đồng bộ lời dặn ghi âm lâm sàng (Whisper STT) | `MessageQueue (RabbitMQ)` (Element) | C&C View | `Dynamic` | RabbitMQ đóng vai trò Message Broker phân tán, đệm thông điệp âm thanh và điều tiết áp lực tải (Backpressure) với prefetch_count=1. |
| **UC06** | Xử lý bất đồng bộ lời dặn ghi âm lâm sàng (Whisper STT) | `TranscriptionWorker Pool` (Element) | C&C View | `Dynamic` | TranscriptionWorker Pool chạy ngầm bóc tách âm thanh bằng mô hình Whisper STT trên GPU RTX 4090 và lưu kết quả vào PostgreSQL. |
| **UC06** | Xử lý bất đồng bộ lời dặn ghi âm lâm sàng (Whisper STT) | `API Gateway` (Element) | Audio Upload Async Sequence | `Dynamic` | Sơ đồ tuần tự thể hiện chi tiết luồng 3 pha: tiếp nhận tức thì 202 Accepted, worker dequeue chạy ngầm, và endpoint GET /status kiểm tra tiến độ. |
| **UC06** | Xử lý bất đồng bộ lời dặn ghi âm lâm sàng (Whisper STT) | `Dead-Letter Queue` (Element) | Audio Upload Async Sequence | `Dynamic` | Dead-Letter Queue tự động cách ly các thông điệp âm thanh lỗi sau 3 lần retry, kích hoạt cờ cảnh báo an ninh và bảo vệ worker pool không bị treo. |

### Kịch bản thuộc tính chất lượng (Quality Attribute Scenario)

| Mã Driver | Tên Yêu Cầu / Ràng Buộc | Cấu Phần / Nhóm Gán | Khung Nhìn (View) | Perspective | Lý Giải Thiết Kế Kiến Trúc (Rationale) |
| :---: | :--- | :--- | :--- | :---: | :--- |
| **ASR-PERF-01** | Độ trễ truy vấn AI giờ cao điểm | `MessageQueue (RabbitMQ)` (Element) | C&C View | `Dynamic` | Hàng đợi bất đồng bộ RabbitMQ giải phóng kết nối cho bác sĩ trong < 120ms (Time-to-Acknowledge), tránh khóa luồng Blocked Threads. |
| **ASR-PERF-01** | Độ trễ truy vấn AI giờ cao điểm | `TranscriptionWorker Pool` (Element) | C&C View | `Dynamic` | TranscriptionWorker áp dụng prefetch_count=1 và xử lý song song, tối ưu hóa thông lượng đạt 22.5 files/phút trên RTX 4090. |
| **ASR-PERF-01** | Độ trễ truy vấn AI giờ cao điểm | `QueryOrchestrator` (Element) | Layered View | `Static` | QueryOrchestrator thực hiện gom mẻ (dynamic batching) và stream kết quả từng token giúp TTFT <= 1.5s. |
| **ASR-SEC-01** | Bảo vệ an toàn dữ liệu y tế PII | `PIIRedactor` (Element) | Layered View | `Static` | PIIRedactor quét tự động qua regex y tế và Named Entity Recognition, khử định danh 100% dữ liệu trước khi gửi sang LLM. |
| **ASR-SEC-01** | Bảo vệ an toàn dữ liệu y tế PII | `Hospital Intranet Air-Gapped Network (TC-02)` (Group) | Physical Deployment View | `Physical` | Vùng mạng nội bộ cô lập cấm kết nối ra Internet, triệt tiêu nguy cơ rò rỉ dữ liệu y tế theo quy định quốc gia. |
| **ASR-SEC-01** | Bảo vệ an toàn dữ liệu y tế PII | `APIGateway` (Element) | C&C View | `Dynamic` | APIGateway phát hiện và chặn các mẫu câu lệnh SQLi và Prompt Injection ngay tại biên trong thời gian <= 50ms. |
| **ASR-AVAIL-01** | Khả năng chịu lỗi khi LLM mất kết nối | `Dead-Letter Queue` (Element) | Audio Upload Async Sequence | `Dynamic` | Dead-Letter Queue cách ly các tác vụ âm thanh lỗi sau 3 lần retry, bảo vệ worker pool không bị treo và đảm bảo zero crash. |
| **ASR-AVAIL-01** | Khả năng chịu lỗi khi LLM mất kết nối | `Dịch vụ LLM nội bộ (E-04)` (Element) | System Context | `Static` | Mô hình dự phòng CPU backup được kích hoạt qua Circuit Breaker trong vòng <= 3.0s khi tiến trình GPU gặp sự cố OOM. |

### Ràng buộc kinh doanh (Business Constraint)

| Mã Driver | Tên Yêu Cầu / Ràng Buộc | Cấu Phần / Nhóm Gán | Khung Nhìn (View) | Perspective | Lý Giải Thiết Kế Kiến Trúc (Rationale) |
| :---: | :--- | :--- | :--- | :---: | :--- |
| **BC-01** | Ngân sách dự án tối đa 15,000 USD | `PostgreSQL` (Element) | Layered View | `Static` | Sử dụng PostgreSQL mã nguồn mở hoàn toàn miễn phí, loại bỏ chi phí bản quyền CSDL thương mại (Oracle/SQL Server). |
| **BC-01** | Ngân sách dự án tối đa 15,000 USD | `MessageQueue (RabbitMQ)` (Element) | C&C View | `Dynamic` | RabbitMQ mã nguồn mở đáp ứng đầy đủ yêu cầu message broker phân tán mà không phát sinh chi phí mua license. |
| **BC-01** | Ngân sách dự án tối đa 15,000 USD | `AI Compute Node (GPU RTX 4090)` (Element) | Physical Deployment View | `Physical` | Sử dụng 1 card GPU tiêu dùng RTX 4090 (chi phí ~2.000 USD) thay vì thuê server cloud GPU đắt đỏ, kiểm soát ngân sách trong $15.000. |
| **BC-02** | Hoàn thành và kiểm thử lâm sàng trong 4 tháng | `Business Logic Layer` (Group) | Layered View | `Static` | Tách biệt rõ ràng tầng nghiệp vụ (Business Logic Layer) với tầng lưu trữ và giao diện giúp các nhóm phát triển song song độc lập, rút ngắn thời gian bàn giao trong 4 tháng. |
| **BC-02** | Hoàn thành và kiểm thử lâm sàng trong 4 tháng | `INERExtractor` (Element) | Class Diagram | `Static` | Sử dụng mô hình có sẵn (Pre-trained BioBERT/Whisper) tích hợp qua interface chuẩn, không tốn thời gian huấn luyện lại từ đầu. |

### Ràng buộc kỹ thuật (Technical Constraint)

| Mã Driver | Tên Yêu Cầu / Ràng Buộc | Cấu Phần / Nhóm Gán | Khung Nhìn (View) | Perspective | Lý Giải Thiết Kế Kiến Trúc (Rationale) |
| :---: | :--- | :--- | :--- | :---: | :--- |
| **TC-01** | Hạ tầng 1 GPU NVIDIA RTX 4090 (24GB VRAM) | `AI Compute Node (GPU RTX 4090)` (Element) | Physical Deployment View | `Physical` | Node tính toán AI duy nhất chứa 1 GPU RTX 4090 24GB VRAM phục vụ suy luận Whisper STT và RAG LLM. |
| **TC-01** | Hạ tầng 1 GPU NVIDIA RTX 4090 (24GB VRAM) | `TranscriptionWorker Pool` (Element) | C&C View | `Dynamic` | Worker pool áp dụng prefetch=1 và lượng tử hóa 4-bit/8-bit để vận hành ổn định trong giới hạn 24GB VRAM của 1 GPU. |
| **TC-02** | Dữ liệu bệnh nhân tuyệt đối không ra ngoài internet | `Hospital Intranet Air-Gapped Network (TC-02)` (Group) | Physical Deployment View | `Physical` | Toàn bộ cụm máy chủ và máy trạm được cô lập vật lý trong mạng LAN bệnh viện (air-gapped), không có gateway định tuyến ra Internet. |
| **TC-02** | Dữ liệu bệnh nhân tuyệt đối không ra ngoài internet | `Mạng nội bộ bệnh viện (Cô lập Air-Gapped – TC-02)` (Group/Boundary - `.9`) | System Context | `Static` | Ranh giới hệ thống xác lập phân định mạng nội bộ cô lập (air-gapped), thiết lập tường lửa cấm tuyệt đối mọi luồng dữ liệu (Data Flow) logic và vật lý ra Internet hoặc dịch vụ AI đám mây bên ngoài. |
| **TC-03** | Sử dụng hệ sinh thái công nghệ mã nguồn mở | `PostgreSQL` (Element) | Layered View | `Static` | PostgreSQL 16 mã nguồn mở làm kho dữ liệu quan hệ chính. |
| **TC-03** | Sử dụng hệ sinh thái công nghệ mã nguồn mở | `Qdrant` (Element) | Layered View | `Static` | Qdrant mã nguồn mở làm kho dữ liệu vector embeddings. |
| **TC-03** | Sử dụng hệ sinh thái công nghệ mã nguồn mở | `MessageQueue (RabbitMQ)` (Element) | C&C View | `Dynamic` | RabbitMQ mã nguồn mở làm Message Broker. |
| **TC-03** | Sử dụng hệ sinh thái công nghệ mã nguồn mở | `LocalBERTExtractor` (Element) | Class Diagram | `Static` | Mô hình mã nguồn mở BioBERT và Whisper phục vụ xử lý ngôn ngữ tự nhiên và bóc tách giọng nói. |

---

## 4. MA TRẬN TRUY VẾT MỞ RỘNG LAB 4 - LAB 6 (DECISIONS & ARTIFACTS)

| Mã Quyết Định (ADR) | Tên Quyết Định Kiến Trúc | Nhóm Drivers Phục Vụ | Thành Phần Hiện Thực Hóa | Sơ Đồ Kiến Trúc Thể Hiện | Bài Lab |
| :---: | :--- | :---: | :--- | :--- | :---: |
| **ADR-0001** | Chọn Qdrant On-Premise làm Vector Store | TC-01, TC-02, TC-03, BC-01, ASR-PERF-01 | `VectorDBConnector`, `Qdrant 1.9 Container` (HNSW 768d + Payload) | `LAB4/diagrams/rag_flowchart`, `LAB5/diagrams/c4_level2_container` | **Lab 4** |
| **ADR-0002** | Chọn Metadata Pre-Filtering qua Qdrant Payload Filter | ASR-SEC-01, TC-02, DRV-SEC-01 | `QueryOrchestrator`, `AccessPolicy` (JWT RBAC Engine) | `LAB4/diagrams/rag_sequence`, `LAB4/scripts/simulate_rag_verifier.py` | **Lab 4** |
| **ADR-0003** | Áp dụng Dual-Trigger Dynamic Batching (Batch=4, Wait=50ms) | ASR-PERF-01, TC-01, ASR-AVAIL-01 | `BatchScheduler` (asyncio queue), `LLM Serving Gateway` | `LAB5/diagrams/c4_level3_component`, `LAB5/capacity_estimation.xlsx` | **Lab 5** |
| **ADR-0004** | Thiết kế Khung Guardrails Hạ tầng Đa tầng (Governor, Sandbox, HITL) | ASR-SEC-01, ASR-AVAIL-01, Safety, TC-01 | `Execution Governor`, `Docker Sandbox Container`, `Web UI Approval Gate` | `LAB6/diagrams/caan_hardened_architecture`, `LAB6/sandbox/run_sandbox.sh` | **Lab 6** |

---

## 5. KẾT LUẬN ĐỐI SOÁT KIỂM ĐỊNH (VERIFICATION AUDIT)

- [x] **0 unassigned drivers**: Toàn bộ 14 Architectural Drivers cơ sở và 4 Drivers mở rộng (DRV-FR-01, DRV-FR-02, DRV-MOD-01, DRV-SEC-02) đều có assignments hợp lệ.
- [x] **0 empty perspectives**: Cả 3 Perspective (Static, Dynamic, Physical) đều có views đại diện.
- [x] **0 missing mappings**: Khai báo 13 Mappings (3 Hierarchical Mappings và 10 Non-Hierarchical Mappings) liên kết chặt chẽ từ Cấp độ Hệ thống -> Phân tầng -> Cấu trúc Lớp -> Runtime -> Hạ tầng Vật lý -> Luồng Tuần tự.
- [x] **100% ADR Traceability**: Cả 4 quyết định kiến trúc ADR-0001, ADR-0002, ADR-0003, ADR-0004 đều được ánh xạ trực tiếp tới các kịch bản ASR, ràng buộc kỹ thuật TC, thành phần mã nguồn và sơ đồ tương ứng.
- [x] **XML & URI Integrity**: Mọi XPath fragment (`#/0/...`) và tệp `views/*.asview` đều tồn tại và được nạp thành công với 0 lỗi.
