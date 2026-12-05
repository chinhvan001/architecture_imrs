# ĐẶC TẢ CHI TIẾT 7 KHUNG NHÌN KIẾN TRÚC ARCHITECTURESTUDIO (`views/*.asview`)

**Dự án:** Intelligent Medical Record System (IMRS)  
**Tệp dự án trung tâm:** [`LAB.asproj`](./LAB.asproj)  
**Phương pháp luận:** CMU SEI Views and Beyond (V&B) & C4 Model  
**Tổng số phần tử và quan hệ:** **90 items** trải đều trên 7 Khung nhìn thuộc 3 Góc nhìn (`Static`, `Dynamic`, `Physical`)

---

## 1. TỔNG QUAN PHÂN BỔ KHUNG NHÌN THEO PERSPECTIVES

| STT | Tên Khung Nhìn (View Title) | Perspective | Tệp Mô Hình (.asview) | Số Lượng Item | Phạm Vi Đánh Giá |
| :---: | :--- | :---: | :--- | :---: | :---: |
| 1 | **System Context** | `Static` | [`views/System Context.asview`](./views/System%20Context.asview) | 19 items | Lab 1 |
| 2 | **Layered View** | `Static` | [`views/Layered View.asview`](./views/Layered%20View.asview) | 20 items | Lab 2 |
| 3 | **Class Diagram** | `Static` | [`views/Class Diagram.asview`](./views/Class%20Diagram.asview) | 10 items | Lab 2 |
| 4 | **Data Model** | `Static` | [`views/Data Model.asview`](./views/Data%20Model.asview) | 11 items | Lab 2 |
| 5 | **CC View** | `Dynamic` | [`views/CC View.asview`](./views/CC%20View.asview) | 10 items | Lab 3 |
| 6 | **Audio Upload Async Sequence** | `Dynamic` | [`views/Sequence Async.asview`](./views/Sequence%20Async.asview) | 12 items | Lab 3 |
| 7 | **Physical Deployment View** | `Physical` | [`views/Physical View.asview`](./views/Physical%20View.asview) | 8 items | Lab 1 & Lab 3 |

---

## 2. DANH MỤC PHẦN TỬ VÀ QUAN HỆ CHI TIẾT TRONG TỪNG TỆP `.asview`

### 2.1. System Context View (`views/System Context.asview` — 19 items)

*Định vị ranh giới tĩnh của hệ thống IMRS trong mạng nội bộ bệnh viện cô lập (Air-Gapped).*

| Index | Loại Phần Tử (Type) | Tên Thành Phần (Name) | Trách Nhiệm Kiến Trúc (Responsibilities) & Ràng Buộc |
| :---: | :--- | :--- | :--- |
| `[0]` | Element (Actor) | **Quản trị viên CNTT (E-03)** | Vận hành cụm máy chủ, theo dõi nhật ký bảo mật AILog và xử lý cảnh báo khẩn cấp (ASR-SEC-01). |
| `[1]` | Element (Actor) | **Bác sĩ (E-01)** | Người dùng lâm sàng: tải lên bệnh án, tra cứu phác đồ điều trị, đọc gợi ý AI và ghi âm lời dặn. |
| `[2]` | Element (Actor) | **Bệnh nhân (E-02)** | Chủ thể dữ liệu y tế PII; dữ liệu nhân thân được mã hóa và bảo vệ nghiêm ngặt (TC-02). |
| `[3]` | Element (System) | **IMRS** | Hệ thống lõi: lưu bệnh án, trích xuất NER, khử PII, tra cứu RAG phác đồ điều trị trên GPU nội bộ. |
| `[4]` | Element (System) | **Kênh cảnh báo nội bộ** | Hệ thống con phát hiện và đẩy cảnh báo tức thì khi có tấn công SQLi hoặc sự cố LLM (ASR-SEC-01). |
| `[5]` | Element (System) | **Dịch vụ LLM nội bộ (E-04)** | Hệ thống con AI: vLLM / Ollama trên 1 GPU RTX 4090 24GB VRAM (TC-01) + mô hình dự phòng CPU (ASR-AVAIL-01). |
| `[6]` | Element (System) | **Kho tài liệu phác đồ** | Cơ sở tri thức chuẩn mực của Bộ Y tế và Bệnh viện phục vụ lập chỉ mục vector RAG. |
| `[7]` | Element (System) | **Hệ thống HIS / EHR & Định danh** | Lưu trữ hồ sơ bệnh án gốc và thực hiện xác thực tập trung SSO/LDAP theo khoa/phòng. |
| `[8]` | Element (External) | **Internet / dịch vụ AI đám mây** | Ngoài phạm vi hệ thống – bị cấm theo luật an toàn dữ liệu y tế (Ràng buộc Air-gapped TC-02). |
| `[9]` | Group (Boundary) | **Mạng nội bộ bệnh viện (Cô lập Air-Gapped – TC-02)** | Mọi thành phần và dữ liệu nằm trong mạng LAN cô lập; cấm hoàn toàn kết nối ra Internet (TC-02). |
| `[10]` | Relationship | Khám, lập bệnh án của | Bác sĩ khám và lập bệnh án cho Bệnh nhân (`[1]` $\rightarrow$ `[2]`). |
| `[11]` | Relationship | Tải bệnh án, hỏi đáp phác đồ (HTTPS, giọng nói) | Bác sĩ tương tác với IMRS qua Web GUI và ghi âm lâm sàng (`[1]` $\rightarrow$ `[3]`). |
| `[12]` | Relationship | Vận hành, xem nhật ký bảo mật (HTTPS) | Quản trị viên truy cập bảng điều khiển an ninh và audit log (`[0]` $\rightarrow$ `[3]`). |
| `[13]` | Relationship | Xác thực, lấy vai trò (LDAP/OIDC) | IMRS kết nối với HIS để xác thực người dùng và phân quyền (`[3]` $\rightarrow$ `[7]`). |
| `[14]` | Relationship | Prompt đã che PII $\rightarrow$ stream (HTTP) | IMRS gửi prompt đã khử PII sang Dịch vụ LLM nội bộ và nhận stream token (`[3]` $\rightarrow$ `[5]`). |
| `[15]` | Relationship | Đồng bộ, lập chỉ mục vector | IMRS đồng bộ dữ liệu phác đồ từ Kho tri thức để nạp vào Qdrant (`[3]` $\rightarrow$ `[6]`). |
| `[16]` | Relationship | Cảnh báo tấn công / sự cố LLM | IMRS đẩy cảnh báo an ninh sang Kênh cảnh báo (`[3]` $\rightarrow$ `[4]`). |
| `[17]` | Relationship | Thông báo | Kênh cảnh báo gửi thông báo khẩn cấp tới Quản trị viên (`[4]` $\rightarrow$ `[0]`). |
| `[18]` | Relationship | KHÔNG có kết nối ra ngoài (TC-02 Air-Gapped) | Ranh giới kiểm soát bảo vệ: Triệt tiêu mọi luồng kết nối ra Internet (`[3]` $\rightarrow$ `[8]`). |

---

### 2.2. Layered View (`views/Layered View.asview` — 20 items)

*Đặc tả cấu trúc phân lớp 4 tầng tĩnh tuân thủ nguyên tắc đóng một chiều (Strict Downward Layering).*

| Index | Loại Phần Tử (Type) | Tên Thành Phần (Name) | Trách Nhiệm Kiến Trúc (Responsibilities) |
| :---: | :--- | :--- | :--- |
| `[0]` | Element (Component) | **WebUIController** | Tiếp nhận HTTP request từ trình duyệt, điều hướng giao diện và stream phản hồi AI. |
| `[1]` | Element (Component) | **SpeechInterface** | Tiếp nhận thu âm trực tiếp, chuyển giao tệp âm thanh lời dặn sang pipeline bóc tách STT. |
| `[2]` | Element (Component) | **RecordParser** | Bóc tách bệnh án phi cấu trúc và trích xuất thực thể y khoa (bệnh danh, tên thuốc, liều dùng). |
| `[3]` | Element (Component) | **PIIRedactor** | Quét và che giấu các thông tin định danh cá nhân nhạy cảm (Tên, CMND, SĐT) bảo vệ PII (TC-02). |
| `[4]` | Element (Component) | **QueryOrchestrator** | Điều phối toàn bộ quy trình RAG: lọc câu hỏi, truy vấn vector, gọi LLM nội bộ và tổng hợp kết quả. |
| `[5]` | Element (Component) | **RelationalDBConnector** | Cung cấp interface DAO/ORM kết nối hệ CSDL quan hệ PostgreSQL 16 qua connection pool. |
| `[6]` | Element (Component) | **VectorDBConnector** | Interface client SDK kết nối kho vector Qdrant 1.9, thực hiện truy vấn cosine similarity. |
| `[7]` | Element (Database) | **PostgreSQL 16** | Hệ quản trị CSDL quan hệ lưu trữ hồ sơ bệnh án, thực thể y khoa và nhật ký kiểm toán AILog. |
| `[8]` | Element (Database) | **Qdrant 1.9** | Cơ sở dữ liệu vector nhúng lưu trữ 5.000 chunks phác đồ lâm sàng chuẩn phục vụ tra cứu RAG. |
| `[9]` | Group (Layer) | **Presentation Layer** | Tầng giao diện máy trạm (chứa `WebUIController` và `SpeechInterface`). |
| `[10]` | Group (Layer) | **Business Logic Layer** | Tầng nghiệp vụ xử lý bệnh án, bảo vệ PII và điều phối AI RAG. |
| `[11]` | Group (Layer) | **Persistence Layer** | Tầng truy cập dữ liệu trung gian, đóng gói các connector kết nối CSDL. |
| `[12]` | Group (Layer) | **Database Layer** | Tầng lưu trữ bền vững (PostgreSQL và Qdrant). |
| `[13]` | Relationship | Gửi bệnh án bóc tách | `WebUIController` $\rightarrow$ `RecordParser` (`[0]` $\rightarrow$ `[2]`). |
| `[14]` | Relationship | Gửi câu hỏi tra cứu | `WebUIController` $\rightarrow$ `QueryOrchestrator` (`[0]` $\rightarrow$ `[4]`). |
| `[15]` | Relationship | Chuyển tiếp âm thanh | `SpeechInterface` $\rightarrow$ `RecordParser` (`[1]` $\rightarrow$ `[2]`). |
| `[16]` | Relationship | Khử định danh PII | `RecordParser` $\rightarrow$ `PIIRedactor` (`[2]` $\rightarrow$ `[3]`). |
| `[17]` | Relationship | Lưu hồ sơ & thực thể | `RecordParser` $\rightarrow$ `RelationalDBConnector` (`[2]` $\rightarrow$ `[5]`). |
| `[18]` | Relationship | Truy vấn vector phác đồ | `QueryOrchestrator` $\rightarrow$ `VectorDBConnector` (`[4]` $\rightarrow$ `[6]`). |
| `[19]` | Relationship | Ghi nhật ký truy vấn | `QueryOrchestrator` $\rightarrow$ `RelationalDBConnector` (`[4]` $\rightarrow$ `[5]`). |

---

### 2.3. Class Diagram (`views/Class Diagram.asview` — 10 items)

*Sơ đồ cấu trúc lớp chi tiết của phân hệ RecordParser ứng dụng mẫu thiết kế Strategy Pattern.*

| Index | Loại Phần Tử (Type) | Tên Lớp (Name) | Trách Nhiệm Kiến Trúc (Responsibilities) |
| :---: | :--- | :--- | :--- |
| `[0]` | Element (Class) | **PatientRecord** | Lưu trữ hồ sơ bệnh án: mã hóa tệp thô AES-256, kiểm tra checksum SHA-256 và trạng thái xử lý. |
| `[1]` | Element (Class) | **RecordParser** | Lớp điều phối chính: tiếp nhận bệnh án, tiền xử lý, gọi INERExtractor và xuất MedicalEntities. |
| `[2]` | Element (Class) | **MedicalEntities** | Tập hợp danh sách các thực thể y khoa bóc tách được kèm điểm tin cậy, hỗ trợ xuất JSON/FHIR. |
| `[3]` | Element (Interface) | **INERExtractor** | Interface chiến lược (**Strategy Pattern**) quy định hợp đồng bóc tách thực thể y khoa. |
| `[4]` | Element (Class) | **LocalBERTExtractor** | Lớp cài đặt cụ thể thực thi mô hình BioBERT lượng tử hóa cục bộ trên GPU RTX 4090 (TC-01). |
| `[5]` | Element (Class) | **PIIRedactor** | Module khử định danh thông tin cá nhân nhạy cảm trước khi lưu hoặc chuyển tiếp (TC-02). |
| `[6]` | Relationship | uses | `RecordParser` nhận `PatientRecord` làm tham số đầu vào (`[1]` $\rightarrow$ `[0]`). |
| `[7]` | Relationship | creates | `RecordParser` khởi tạo và trả về đối tượng `MedicalEntities` (`[1]` $\rightarrow$ `[2]`). |
| `[8]` | Relationship | delegates to | `RecordParser` ủy quyền bóc tách cho interface `INERExtractor` (`[1]` $\rightarrow$ `[3]`). |
| `[9]` | Relationship | implements | `LocalBERTExtractor` hiện thực hóa hợp đồng interface `INERExtractor` (`[4]` $\rightarrow$ `[3]`). |

---

### 2.4. Data Model (`views/Data Model.asview` — 11 items)

*Sơ đồ thực thể dữ liệu quan hệ (ERD) với ký hiệu Crow's Foot và chuẩn hóa bảo vệ PII.*

| Index | Loại Phần Tử (Type) | Tên Thực Thể (Name) | Trách Nhiệm & Các Thuộc Tính Khóa |
| :---: | :--- | :--- | :--- |
| `[0]` | Element (Entity) | **Patient** | Bệnh nhân: `id` (PK), `mrn` (Unique), `full_name_masked`, `phone_hash`, năm sinh, giới tính. |
| `[1]` | Element (Entity) | **Doctor** | Bác sĩ / Cán bộ y tế: `id` (PK), `employee_code` (Unique), `full_name`, khoa phòng, vai trò. |
| `[2]` | Element (Entity) | **MedicalRecord** | Hồ sơ bệnh án: `id` (PK), `patient_id` (FK), `doctor_id` (FK), `encrypted_raw_text`, `sanitized_text`, `parse_status`, `retry_count`. |
| `[3]` | Element (Entity) | **MedicalEntity** | Thực thể y khoa NER: `id` (PK), `medical_record_id` (FK), `entity_type`, `normalized_name`, `confidence_score`. |
| `[4]` | Element (Entity) | **AILog** | Nhật ký AI & Audit: `id` (PK), `doctor_id` (FK), `query_type`, `sanitized_query`, các cột Nullable khi Gateway chặn (`ai_response_text`, `ttft_ms`). |
| `[5]` | Relationship | sở hữu (1 .. 0..*) | 1 Patient sở hữu 0 đến nhiều MedicalRecord (`[0]` $\rightarrow$ `[2]`). |
| `[6]` | Relationship | lập hồ sơ (1 .. 0..*) | 1 Doctor lập 0 đến nhiều MedicalRecord (`[1]` $\rightarrow$ `[2]`). |
| `[7]` | Relationship | trích xuất (1 .. 0..*) | 1 MedicalRecord bóc tách 0 đến nhiều MedicalEntity (`[2]` $\rightarrow$ `[3]`). |
| `[8]` | Relationship | thực hiện (1 .. 0..*) | 1 Doctor thực hiện 0 đến nhiều lượt truy vấn AI (`[1]` $\rightarrow$ `[4]`). |
| `[9]` | Relationship | tra cứu (1 .. 0..*) | 1 Patient được tra cứu trong 0 hoặc nhiều AILog (`[0]` $\rightarrow$ `[4]`). |
| `[10]` | Relationship | tham chiếu (1 .. 0..*) | 1 MedicalRecord được đối soát trong 0 hoặc nhiều AILog (`[2]` $\rightarrow$ `[4]`). |

---

### 2.5. Component & Connector View (`views/CC View.asview` — 10 items)

*Đặc tả cấu trúc tính toán thời gian chạy (Runtime Architecture) với các Ports và Connectors giao thức.*

| Index | Loại Phần Tử (Type) | Tên Thành Phần (Name) | Trách Nhiệm Runtime & Giao Thức |
| :---: | :--- | :--- | :--- |
| `[0]` | Element (Component) | **WebClient** | Trình duyệt bác sĩ ghi âm, tải lên file audio và thực hiện polling nhận trạng thái cập nhật. |
| `[1]` | Element (Component) | **APIGateway** | Reverse Proxy (FastAPI/Nginx) thẩm định JWT, lưu audio thô, publish event và phản hồi `202 Accepted` tức thì ($<120$ms). |
| `[2]` | Element (Queue) | **MessageQueue (RabbitMQ)** | Message Broker phân tán, đệm thông điệp, điều tiết tải (Backpressure) và cách ly lỗi qua Dead-Letter Queue. |
| `[3]` | Element (Worker Pool) | **TranscriptionWorker Pool** | Nhóm worker Python chạy ngầm thực thi mô hình Whisper Medium trên 1 GPU RTX 4090 với `prefetch=1` (TC-01). |
| `[4]` | Element (Database) | **Database (PostgreSQL 16)** | Hệ quản trị CSDL lưu trữ hồ sơ bệnh án, trạng thái PENDING/PROCESSING/COMPLETED và nhật ký kiểm toán. |
| `[5]` | Relationship | Connector: HTTPS / REST | Giao tiếp đồng bộ Request-Response qua TLS 1.3 / TCP:443 (`[0]` $\rightarrow$ `[1]`). |
| `[6]` | Relationship | Connector: AMQP 0-9-1 | Giao tiếp bất đồng bộ Publish qua TCP:5672 với `delivery_mode=2` (`[1]` $\rightarrow$ `[2]`). |
| `[7]` | Relationship | Connector: Competing Consumers | Phân phối tác vụ qua AMQP Push với QoS `prefetch_count=1` (`[2]` $\rightarrow$ `[3]`). |
| `[8]` | Relationship | Connector: SQL / TCP | Lưu kết quả bóc tách và audit log qua kết nối TCP:5432 (`[3]` $\rightarrow$ `[4]`). |
| `[9]` | Relationship | Connector: SQL Repository / Pool | Khởi tạo bản ghi PENDING ban đầu và truy vấn trạng thái polling qua DAO Layer (`[1]` $\rightarrow$ `[4]`). |

---

### 2.6. Asynchronous Sequence View (`views/Sequence Async.asview` — 12 items)

*Sơ đồ tuần tự xử lý âm thanh bất đồng bộ 3 pha kết hợp cơ chế thử lại và Dead-Letter Queue.*

| Index | Loại Phần Tử (Type) | Tên Thực Thể (Name) | Vai Trò Trong Chuỗi Tương Tác |
| :---: | :--- | :--- | :--- |
| `[0]` | Element (Actor) | **Doctor** | Bác sĩ điều trị gửi yêu cầu tải lên file âm thanh và kiểm tra tiến trình. |
| `[1]` | Element (Boundary) | **API Gateway** | Tiếp nhận file, ghi nhận task PENDING, publish sự kiện và trả HTTP 202 Accepted ($<120$ms). |
| `[2]` | Element (Queue) | **Audio Task Queue** | Hàng đợi RabbitMQ lưu trữ bền vững và phân phối task cho worker pool. |
| `[3]` | Element (Control) | **Transcription Worker** | Tiến trình chạy ngầm thực thi Whisper Medium trên GPU RTX 4090. |
| `[4]` | Element (Queue) | **Dead-Letter Queue** | Hàng đợi cách ly các thông điệp âm thanh lỗi sau 3 lần retry thất bại (`audio_failed_dlq`). |
| `[5]` | Element (Database) | **PostgreSQL Database** | Lưu trữ bệnh án, cập nhật trạng thái vòng đời và lưu vết audit log. |
| `[6]` | Relationship | 1. POST /audio/upload | Pha 1: Bác sĩ tải lên tệp âm thanh lời dặn (`[0]` $\rightarrow$ `[1]`). |
| `[7]` | Relationship | 2. Publish Event & 202 Ack | Pha 1: Gateway đẩy sự kiện vào RabbitMQ và phản hồi tức thì 202 Accepted (`[1]` $\rightarrow$ `[2]`). |
| `[8]` | Relationship | 3. Dequeue Task & Inference | Pha 2: Worker dequeue và chạy Whisper trên GPU RTX 4090 (`[2]` $\rightarrow$ `[3]`). |
| `[9]` | Relationship | 4. Save Text & Log | Pha 2: Cập nhật trạng thái COMPLETED và lưu audit log (`[3]` $\rightarrow$ `[5]`). |
| `[10]` | Relationship | 5. GET /status Polling | Pha 3: Bác sĩ kiểm tra tiến trình và nhận kết quả bóc tách (`[0]` $\rightarrow$ `[1]`). |
| `[11]` | Relationship | 6. Route to DLQ (on fail) | Xử lý lỗi: Tự động chuyển thông điệp vào DLQ sau 3 lần thất bại (`[3]` $\rightarrow$ `[4]`). |

---

### 2.7. Physical Deployment View (`views/Physical View.asview` — 8 items)

*Đặc tả cấu trúc triển khai hạ tầng phần cứng nội bộ tuân thủ ngân sách BC-01, 1 GPU TC-01 và mạng Air-Gapped TC-02.*

| Index | Loại Phần Tử (Type) | Tên Nút Triển Khai (Name) | Cấu Hình Kỹ Thuật & Ràng Buộc |
| :---: | :--- | :--- | :--- |
| `[0]` | Element (Node) | **AI Compute Node (GPU RTX 4090)** | Máy chủ AI chuyên dụng trang bị **1 GPU NVIDIA RTX 4090 (24GB VRAM)** (TC-01). Chạy Whisper & vLLM. |
| `[1]` | Element (Node) | **Application Server Node** | Máy chủ ứng dụng (CPU 16 cores, 64GB RAM): chạy API Gateway, RabbitMQ Broker và MinIO. |
| `[2]` | Element (Node) | **Database Server Node** | Máy chủ cơ sở dữ liệu độc lập (NVMe SSD RAID 10): chạy PostgreSQL 16 và Qdrant 1.9. |
| `[3]` | Element (Node) | **Hospital Workstation** | Máy trạm bác sĩ tại các khoa phòng lâm sàng (trình duyệt web kết nối qua mạng LAN). |
| `[4]` | Group (Network) | **Hospital Air-Gapped Network (TC-02)** | Vùng mạng nội bộ bệnh viện hoàn toàn cô lập vật lý, không có kết nối ra Internet (TC-02). |
| `[5]` | Relationship | Internal PCIe / 10GbE | Kênh truyền thông nội bộ tốc độ cao giữa Application Server và AI Compute Node (`[1]` $\rightarrow$ `[0]`). |
| `[6]` | Relationship | Dedicated DB Link | Kết nối mạng nội bộ chuyên dụng truy vấn CSDL PostgreSQL & Qdrant (`[1]` $\rightarrow$ `[2]`). |
| `[7]` | Relationship | Hospital LAN (TLS 1.3) | Kết nối máy trạm bác sĩ tới API Gateway qua mạng cáp nội bộ bệnh viện (`[3]` $\rightarrow$ `[1]`). |

---

## 3. KIỂM ĐỊNH TOÀN VẸN MÔ HÌNH HÓA (VERIFICATION SUMMARY)

- **Cú pháp XMI Metamodel:** 100% tệp `.asview` tuân thủ đúng namespace `http://architecturestudio_project_model/1.0` và GMF notation `http://www.eclipse.org/gmf/runtime/1.0.1/notation`.
- **Độ tương thích với `LAB.asproj`:** 7 view references trong `LAB.asproj` trỏ chính xác vào root fragment `#/0` của cả 7 tệp `.asview`.
- **Độ sẵn sàng mở trên ArchitectureStudio:** Đã kiểm chứng tự động bằng bộ nạp Java Adoptium & Eclipse EMF: **100% nạp thành công với 0 lỗi / 0 exception**.
