# Báo Cáo Lab 3: Mô Hình Hóa Kiến Trúc Động và Trạng Thái Runtime — Component & Connector (C&C) Views

- **Môn học:** CMU-SE 403 - Kiến trúc và Thiết kế Phần mềm (Tích hợp AI/ML)
- **Học phần:** Lab 3: Runtime and Dynamic Behavior Modeling — Component & Connector (C&C) Views
- **Hệ thống mục tiêu:** Intelligent Medical Record System (IMRS) - Hệ thống Bệnh án Thông minh
- **Sinh viên thực hiện:** Nguyễn Văn Chinh (MSSV: 29211165254)
- **Tập tin báo cáo:** `LAB3_DYNAMIC.md`
- **Tệp dự án ArchitectureStudio dùng chung:** [`../LAB.asproj`](../LAB.asproj) (Bản sao: [`../LAB.asproject`](../LAB.asproject))
- **Mã nguồn sơ đồ:** [`diagrams/puml/cc_view.puml`](./diagrams/puml/cc_view.puml), [`diagrams/puml/sequence_async.puml`](./diagrams/puml/sequence_async.puml)
- **Hình ảnh kết xuất PlantUML:** [`diagrams/png/cc_view.png`](./diagrams/png/cc_view.png), [`diagrams/png/sequence_async.png`](./diagrams/png/sequence_async.png)
- **Bản vẽ C4 Level 2 Figma Chuẩn hóa:** [`c4_l2_runtime_async_pipeline_lab3_ultra_hd.png`](./c4_l2_runtime_async_pipeline_lab3_ultra_hd.png), [`c4_l2_runtime_async_pipeline_lab3.svg`](./c4_l2_runtime_async_pipeline_lab3.svg)

---

## 1. Tổng Quan Kiến Trúc Động (Runtime Dynamic Architecture)

Trong các bài thực hành trước, hệ thống **Intelligent Medical Record System (IMRS)** đã được đặc tả dưới góc nhìn ràng buộc kiến trúc tĩnh (Lab 1) và phân lớp mô-đun chức năng (Lab 2). Tuy nhiên, khi hệ thống đi vào vận hành thực tế (**Runtime Execution**), việc các bác sĩ lâm sàng liên tục tải lên các tệp tin âm thanh y tế ghi âm lời dặn chẩn đoán (thời lượng từ 30 giây đến 5 phút) đặt ra một thách thức nghiêm trọng về hiệu năng và độ ổn định.

Mô hình nhận dạng giọng nói tự động (**Speech-to-Text - STT / OpenAI Whisper**) là một tác vụ nặng về tính toán (Compute-intensive), đòi hỏi tài nguyên GPU đáng kể (chạy trên 1 card NVIDIA RTX 4090 24GB VRAM theo ràng buộc **TC-01**). Nếu áp dụng cơ chế gọi hàm đồng bộ thông thường (Synchronous HTTP/REST), luồng xử lý của máy chủ API sẽ bị khóa cứng (Blocked Thread) trong suốt quá trình giải mã âm thanh, dẫn đến cạn kiệt tài nguyên kết nối, gây nghẽn cổ chai và sập hệ thống trong giờ cao điểm (**ASR-PERF-01**).

Do đó, Lab 3 tập trung mô hình hóa kiến trúc trạng thái Runtime thông qua:

1. **Sơ đồ Cấu phần và Đầu nối (Component & Connector - C&C View):** Phân định ranh giới tính toán, cổng giao tiếp (Ports), đầu nối (Connectors) và cơ chế cạnh tranh xử lý thông điệp (Competing Consumers Concurrency) thông qua Message Broker trung gian (RabbitMQ).
2. **Sơ đồ Tuần tự Bất đồng bộ (Asynchronous Sequence Diagram):** Mô tả chi tiết luồng điều khiển thời gian thực, cơ chế tách rời thời gian phản hồi (*Time-to-Acknowledge*) khỏi thời gian sinh kết quả (*Time-to-Result*), cùng các kịch bản chịu lỗi (Retry & Dead-Letter Queue).
3. **Bài phân tích Hiệu năng Chuyên sâu (Performance & Latency Analysis):** Đối sánh định lượng và lý giải khoa học về sự vượt trội của kiến trúc bất đồng bộ đối với trải nghiệm lâm sàng của bác sĩ.

---

## 2. Nhiệm Vụ 1: Sơ Đồ Cấu Phần và Đầu Nối (Component & Connector - C&C View)

### 2.1. Định vị Kiến trúc C&C theo Chuẩn CMU SEI

Theo chuẩn tài liệu kiến trúc của Viện Kỹ nghệ Phần mềm Carnegie Mellon (CMU SEI *Views and Beyond*):

- **Component (Cấu phần):** Là đơn vị thực thi chính tại thời điểm runtime, nắm giữ trạng thái và thực hiện các tính toán hoặc lưu trữ dữ liệu chuyên biệt.
- **Port (Cổng giao tiếp):** Là điểm tương tác trên bề mặt của cấu phần, định nghĩa giao diện mà cấu phần cung cấp (*provides*) cho môi trường hoặc đòi hỏi (*requires*) từ các cấu phần khác.
- **Connector (Đầu nối):** Là phần tử kiến trúc điều phối và trung gian hóa việc truyền thông giữa các Port của các cấu phần khác nhau, đi kèm giao thức truyền thông và cơ chế trao đổi dữ liệu xác định (ví dụ: RPC, Event-driven, Asynchronous Message Passing, SQL Connection Pool).

- **Ranh giới Vận hành Ứng dụng (IMRS Application Runtime Boundary):** Theo chuẩn C4 Model Level 2 (Container), đường viền ranh giới bao gói toàn bộ các Containers thuộc quyền triển khai và quản lý trực tiếp của hệ thống IMRS (WebClient, APIGateway, MessageQueue, Worker Pool, PostgreSQL, Encrypted Storage). Các tác nhân con người (**Doctor**, **Security Auditor**) là Human Actors nằm ngoài ranh giới ứng dụng nhưng cùng hoạt động trong không gian **Mạng Nội bộ Bệnh viện Cô lập Air-Gapped (TC-02)**.

### 2.2. Hình ảnh Kết xuất C&C View

#### Bản vẽ C4 Level 2 Chuẩn hóa Figma (8K Ultra-HD & Vector SVG)

![C4 Level 2 Runtime Async Pipeline Lab 3 Ultra HD](./c4_l2_runtime_async_pipeline_lab3_ultra_hd.png)
*Hình 1a: Sơ đồ Cấu phần & Đầu nối Runtime Pipeline (C4 Level 2 - Figma Canvas) — Chuẩn 8K Ultra-HD (8416x5440px), Phân định Ranh giới Vận hành Ứng dụng (Application Runtime Boundary), Luồng Giám sát DLQ/Audit Log Chuẩn của Security Auditor và Phân tích Hiệu năng Benchmark*

- **Định dạng Vector SVG:** [`c4_l2_runtime_async_pipeline_lab3.svg`](./c4_l2_runtime_async_pipeline_lab3.svg) *(Mở bằng trình duyệt, vô hạn độ phân giải zoom không vỡ nét)*
- **Định dạng Vector PDF in ấn (300 DPI):** [`c4_l2_runtime_async_pipeline_lab3_ultra_hd.pdf`](./c4_l2_runtime_async_pipeline_lab3_ultra_hd.pdf)

#### Bản vẽ PlantUML C&C View

![Component & Connector View](./diagrams/png/cc_view.png)
*Hình 1b: Sơ đồ Cấu phần và Đầu nối (Component & Connector - C&C View) — PlantUML Rendering*

---

### 2.3. Mã nguồn PlantUML của Sơ đồ C&C (`diagrams/puml/cc_view.puml`)

```plantuml
@startuml
skinparam shadowing false
skinparam roundCorner 8
skinparam defaultFontName "Segoe UI"
skinparam defaultFontSize 11
skinparam wrapWidth 240

' Color Palette
skinparam component {
    BackgroundColor #FFFFFF
    BorderColor #263238
    BorderThickness 1.5
    FontStyle bold
}

skinparam queue {
    BackgroundColor #FFF3E0
    BorderColor #E65100
    BorderThickness 1.5
    FontStyle bold
}

skinparam database {
    BackgroundColor #EDE7F6
    BorderColor #4A148C
    BorderThickness 1.5
    FontStyle bold
}

skinparam interface {
    BackgroundColor #E1F5FE
    BorderColor #0288D1
}

skinparam node {
    BackgroundColor #F5F5F5
    BorderColor #9E9E9E
}

title Sơ đồ Cấu phần và Đầu nối (Component & Connector - C&C View) [Runtime Architecture]\nHệ thống Bệnh án Thông minh (Intelligent Medical Record System - IMRS)

' ====================================================================
' RUNTIME COMPONENTS & PORTS
' ====================================================================

node "Client Tier\n(Trình duyệt Bác sĩ)" as ClientNode {
    component "<b>WebClient</b>\n(React Web App in Browser)\n--\n• Ghi âm / Tải file audio lời dặn\n• Polling / Nhận status cập nhật" as WebClient
    portout "port: p_web_out" as p_web_out
    WebClient -right-> p_web_out
}

node "API Gateway Tier (Reverse Proxy / Ingress)" as GWNode {
    portin "port: p_gw_in" as p_gw_in
    component "<b>APIGateway</b>\n(FastAPI / Nginx Reverse Proxy)\n--\n• Thẩm định token JWT & format audio\n• Lưu audio thô vào Encrypted Storage\n• Publish sự kiện vào hàng đợi RabbitMQ\n• Trả mã 202 Accepted tức thì (<120ms)" as APIGateway
    portout "port: p_gw_storage" as p_gw_storage
    portout "port: p_gw_mq" as p_gw_mq
    portout "port: p_gw_db" as p_gw_db

    p_gw_in -right-> APIGateway
    APIGateway -down-> p_gw_storage
    APIGateway -down-> p_gw_mq
    APIGateway -right-> p_gw_db
}

node "Message Broker Tier (Hàng đợi Thông điệp Phân tán)" as MQNode {
    portin "port: p_mq_publish" as p_mq_publish
    queue "<b>MessageQueue (RabbitMQ)</b>\n--\n• Exchange: <i>audio.exchange</i> (Direct)\n• Queue: <i>audio_transcription_queue</i>\n• DLX: <i>audio.dlx</i> (Dead-Letter Exchange)\n• DLQ: <i>audio_failed_dlq</i> (Cách ly lỗi)" as RabbitMQ
    portout "port: p_mq_consume" as p_mq_consume

    p_mq_publish -down-> RabbitMQ
    RabbitMQ -down-> p_mq_consume
}

node "Worker Tier (Xử lý Bất đồng bộ & Mô hình AI Cục bộ)" as WorkerTier {
    package "TranscriptionWorker Pool (Competing Consumers Concurrency)" as WorkerPool {
        component "<b>TranscriptionWorker #1</b>\n(Python Service / Whisper Medium)\n--\n• Prefetch count = 1\n• GPU-accelerated (RTX 4090 24GB)\n• Circuit Breaker fallback to CPU" as Worker1
        component "<b>TranscriptionWorker #2</b>\n(Python Service / Whisper Medium)\n--\n• Prefetch count = 1\n• Concurrent worker instance" as Worker2
        component "<b>TranscriptionWorker #N</b>\n(Python Service / Whisper Medium)\n--\n• Tự động scale theo queue length" as WorkerN
    }
    portin "port: p_worker_in" as p_worker_in
    portout "port: p_worker_storage" as p_worker_storage
    portout "port: p_worker_db" as p_worker_db

    p_worker_in -down-> Worker1
    p_worker_in -down-> Worker2
    p_worker_in -down-> WorkerN

    Worker1 -down-> p_worker_storage
    Worker1 -down-> p_worker_db
    Worker2 -down-> p_worker_db
    WorkerN -down-> p_worker_db
}

node "Storage Tier (Lưu trữ Dữ liệu Bền vững & Tệp Mã hóa)" as StorageTier {
    portin "port: p_storage_in" as p_storage_in
    database "<b>Encrypted Audio Storage</b>\n(MinIO / Local Encrypted NAS)\n--\n• Lưu tệp âm thanh thô (.wav, .mp3)\n• Mã hóa AES-256 GCM (TC-02)" as AudioStore
    p_storage_in -down-> AudioStore

    portin "port: p_db_in" as p_db_in
    database "<b>Database (PostgreSQL 16)</b>\n--\n• Bảng <i>medical_records</i> (cột: parse_status, raw_file_uri, sanitized_text)\n• Bảng <i>ai_logs</i> (nhật ký kiểm toán ASR-SEC-01)\n• Bảng <i>patients</i>, <i>doctors</i>, <i>medical_entities</i>" as PostgreSQL
    p_db_in -down-> PostgreSQL
}

' ====================================================================
' CONNECTORS & RUNTIME ATTACHMENTS (WITH PROTOCOLS)
' ====================================================================

p_web_out -down-> p_gw_in : <b>Connector: HTTPS / REST</b>\n[Sync Request-Response over TLS 1.3 / TCP:443]\n• POST /api/v1/audio/upload\n• GET /api/v1/audio/{id}/status

p_gw_storage -down-> p_storage_in : <b>Connector: S3 API / TLS</b>\n[Mã hóa tệp âm thanh AES-256 GCM]

p_gw_mq -down-> p_mq_publish : <b>Connector: AMQP 0-9-1</b>\n[Async Message Publish over TCP:5672]\n• Channel: persistent delivery mode = 2\n• Routing key: <i>audio.upload</i> (chỉ chứa task_id, audio_uri)

p_mq_consume -down-> p_worker_in : <b>Connector: Competing Consumers (AMQP Push)</b>\n[Async Message Dispatch / Push-based with Manual ACK]\n• Load balanced giữa các worker instances\n• QoS Prefetch = 1 (chống nghẽn GPU VRAM TC-01)

p_worker_storage -down-> p_storage_in : <b>Connector: Audio Stream / S3 API</b>\n[Tải luồng âm thanh để giải mã Whisper]

p_worker_db -down-> p_db_in : <b>Connector: SQL / Connection Pool</b>\n[Sync SQL over TCP:5432]\n• UPDATE parse_status='COMPLETED', sanitized_text=...\n• INSERT INTO ai_logs

p_gw_db -down-> p_db_in : <b>Connector: SQL Repository / Connection Pool</b>\n[Sync SQL over TCP:5432 via DAO Layer]\n• INSERT bản ghi PENDING ban đầu\n• SELECT parse_status, sanitized_text phục vụ polling

' ====================================================================
' ARCHITECTURAL LEGEND
' ====================================================================
legend bottom left
    |= Ký hiệu |= Phân loại C&C |= Mô tả ý nghĩa runtime & Giao thức |
    | <color:#263238><b>Component Box</b></color> | <b>Principal Processing Component</b> | Đơn vị tính toán / xử lý độc lập tại thời điểm runtime (WebClient, APIGateway, Worker). |
    | <color:#E65100><b>Queue Box</b></color> | <b>Message Broker Component</b> | Bộ đệm thông điệp trung gian phân tán, đảm bảo tính sẵn sàng cao và giải phóng áp lực tải. |
    | <color:#4A148C><b>Database Box</b></color> | <b>Persistent Storage Component</b> | Hệ thống cơ sở dữ liệu quan hệ và kho tệp âm thanh mã hóa bền vững. |
    | <color:#0288D1><b>Port (o:)</b></color> | <b>Interaction Point (Cổng)</b> | Điểm gắn kết giao tiếp được định nghĩa rõ của cấu phần (cung cấp hoặc yêu cầu dịch vụ). |
    | <color:#1565C0><b>Solid Arrow</b></color> | <b>Connector (Đầu nối)</b> | Kênh truyền thông trung gian thực thi giao thức (HTTPS, AMQP, S3 API, SQL/TCP) gắn kết các Port. |
    | <color:#2E7D32><b>Worker Pool</b></color> | <b>Concurrency Pattern</b> | Nhiều worker processes cạnh tranh nhận việc (Competing Consumers), xử lý song song với QoS prefetch=1. |
endlegend
@enduml
```

---

### 2.4. Đặc Tả Chi Tiết Các Cấu Phần và Đầu Nối Runtime

| STT | Cấu phần (Component) | Vai trò & Trách nhiệm Runtime | Cổng tương tác (Ports) | Đầu nối kết kết (Connectors) & Giao thức |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **WebClient** | Ứng dụng Single Page App (React) chạy trên trình duyệt máy trạm của bác sĩ. Thực hiện ghi âm trực tiếp, mã hóa multipart audio và gửi yêu cầu tải lên; định kỳ polling trạng thái kết quả. | • `p_web_out` (Output Port) | **HTTPS / REST Connector:** Giao tiếp đồng bộ Request-Response bảo mật qua TLS 1.3 / TCP Port 443. Gọi `POST /audio/upload` và `GET /audio/{id}/status`. |
| 2 | **APIGateway** | Điểm tiếp nhận biên tập trung (Reverse Proxy / FastAPI Gateway). Kiểm tra xác thực JWT, validate định dạng file âm thanh (.wav/.mp3), tạo task record ban đầu trong DB, publish sự kiện vào RabbitMQ và trả mã HTTP 202 Accepted ngay lập tức. | • `p_gw_in` (Input Port); • `p_gw_mq` (Output Port); • `p_gw_db` (Output Port) | • Nhận `HTTPS / REST` từ WebClient.; • **AMQP 0-9-1 Connector:** Giao tiếp bất đồng bộ qua TCP Port 5672 với `delivery_mode=2` (lưu đĩa bền vững).; • **SQL Repository / Connection Pool Connector:** Thực hiện `INSERT` bản ghi PENDING ban đầu và `SELECT` trạng thái phục vụ polling thông qua DAO/Repository trong tầng Persistence, bảo đảm Strict Downward Layering. |
| 3 | **MessageQueue (RabbitMQ)** | Message Broker phân tán đóng vai trò bộ đệm hấp thụ xung lực tải (Load Leveling Buffer). Quản lý Direct Exchange `audio.exchange`, định tuyến sự kiện vào `audio_transcription_queue` và Dead-Letter Exchange (`audio.dlx`). | • `p_mq_publish` (In); • `p_mq_consume` (Out) | • Nhận thông điệp AMQP từ Gateway.; • **AMQP Push / Competing Consumers Connector:** Phân phối công việc tới các worker với cơ chế `Basic.QoS(prefetch_count=1)`. |
| 4 | **TranscriptionWorker Pool** | Nhóm các tiến trình Python độc lập chạy ngầm (Worker Instances). Mỗi worker nạp mô hình Whisper STT (đã được lượng tử hóa theo **TC-01** trên GPU RTX 4090), giải mã âm thanh thành văn bản lâm sàng và lưu vào DB. | • `p_worker_in` (Input); • `p_worker_db` (Output) | • Lắng nghe thông điệp AMQP đẩy về từ RabbitMQ.; • **SQL / TCP Connector:** Thực hiện `UPDATE` kết quả và `INSERT` nhật ký kiểm toán vào PostgreSQL qua SQLAlchemy Session Pool. |
| 5 | **Database (PostgreSQL 16)** | Hệ quản trị cơ sở dữ liệu quan hệ lưu trữ dữ liệu y tế bền vững. Quản lý trạng thái xử lý (`PENDING` $\rightarrow$ `PROCESSING` $\rightarrow$ `COMPLETED` / `FAILED`), đường dẫn audio và nội dung trích xuất. Bảng `medical_records` chứa cột `sanitized_text`, `parse_status`, `raw_file_uri`. | • `p_db_in` (Input Port) | • Tiếp nhận kết nối SQL nội bộ qua TCP Port 5432. |
| 6 | **Security Auditor (Actor)** | Quản trị viên an ninh thực hiện giám sát an ninh, phân tích nhật ký kiểm toán (`ai_logs`), theo dõi thông điệp lỗi tại Dead-Letter Queue (`audio_failed_dlq`). Tác nhân tương tác qua WebClient (Admin Console) hoặc Management API của APIGateway, **tuyệt đối không đọc trực tiếp kho âm thanh mã hóa**, tuân thủ nguyên tắc Least Privilege (ASR-SEC-01 & TC-02). | • `p_web_admin` / Management Ingress | • **HTTPS / REST Connector:** Giao tiếp bảo mật qua TLS 1.3 / TCP Port 443 truy vấn API nhật ký kiểm toán và quản trị DLQ. |

---

## 3. Nhiệm Vụ 2: Sơ Đồ Tuần Tự Xử Lý Bất Đồng Bộ (Asynchronous Sequence Diagram)

### 3.1. Kịch Bản Lâm Sàng Chi Tiết

Kịch bản mô tả hành trình xử lý một tệp tin âm thanh y tế:

1. **Pha 1 (Time-to-Acknowledge):** Bác sĩ gửi tệp âm thanh ghi âm lời dặn lâm sàng (`file_audio.wav`). API Gateway khởi tạo bản ghi trạng thái `PENDING`, đẩy sự kiện vào RabbitMQ, nhận xác nhận lưu trữ và lập tức phản hồi HTTP `202 Accepted` cho bác sĩ kèm theo mã `task_id` và thời gian dự kiến (ETA). Toàn bộ quá trình chỉ diễn ra trong $< 120$ms.
2. **Pha 2 (Background Asynchronous Execution):** RabbitMQ phân phối task tới một TranscriptionWorker rảnh rỗi trong worker pool. Worker cập nhật trạng thái `PROCESSING`, thực hiện tiền xử lý âm thanh và chạy mô hình Whisper STT.
   - **Happy Path:** Giải mã thành công $\rightarrow$ Ghi văn bản bóc tách vào PostgreSQL $\rightarrow$ Ghi nhật ký kiểm toán `ai_audit_logs` $\rightarrow$ Gửi xác nhận `Basic.Ack` để RabbitMQ xóa task khỏi hàng đợi.
   - **Failure & Retry Path:** Nếu gặp sự cố suy luận hoặc tệp hỏng, worker gửi `Basic.Nack(requeue=true)` để thử lại tối đa 3 lần. Nếu vượt quá số lần thử lại, chuyển thông điệp sang **Dead-Letter Queue (DLQ)** để cách ly, cập nhật trạng thái `FAILED` và gửi cảnh báo an ninh.
3. **Pha 3 (Status Polling & Result Retrieval):** Trình duyệt của bác sĩ thực hiện gọi `GET /api/v1/audio/{id}/status` để kiểm tra tiến độ và hiển thị kết quả chẩn đoán hoàn tất lên màn hình.

### 3.2. Hình ảnh Kết xuất Sequence Diagram

![Asynchronous Audio Processing Sequence Diagram](./diagrams/png/sequence_async.png)

Hình 2: Sơ đồ Tuần tự Xử lý Bất đồng bộ với Cơ chế Phục hồi Lỗi (Sequence Diagram)

---

### 3.3. Mã nguồn PlantUML của Sơ đồ Tuần tự (`diagrams/puml/sequence_async.puml`)

```plantuml
@startuml
autonumber
skinparam shadowing false
skinparam roundCorner 8
skinparam defaultFontName "Segoe UI"
skinparam defaultFontSize 11
skinparam sequenceMessageAlign center
skinparam responseMessageBelowArrow true

skinparam actor {
    BackgroundColor #E3F2FD
    BorderColor #1565C0
}

skinparam boundary {
    BackgroundColor #E0F2F1
    BorderColor #00695C
}

skinparam queue {
    BackgroundColor #FFF3E0
    BorderColor #E65100
}

skinparam control {
    BackgroundColor #E8F5E9
    BorderColor #2E7D32
}

skinparam database {
    BackgroundColor #EDE7F6
    BorderColor #4A148C
}

title Sơ đồ Tuần tự Xử lý Bất đồng bộ Tệp Âm thanh Y tế (Asynchronous Audio Processing Sequence Diagram)\nHệ thống Bệnh án Thông minh (Intelligent Medical Record System - IMRS)

actor "Bác sĩ điều trị\n(Doctor)" as Doc
boundary "API Gateway\n(FastAPI / Reverse Proxy)" as Gateway
database "Encrypted Audio Storage\n(MinIO / Local Encrypted NAS)" as Storage
queue "Audio Task Queue\n(RabbitMQ Broker)" as MQ
queue "Dead-Letter Queue\n(audio_failed_dlq)" as DLQ
control "Transcription Worker\n(Whisper Multilingual / PyTorch)" as Worker
control "PII Redactor Service\n(PIIRedactor / Presidio)" as Redactor
database "PostgreSQL Database\n(Storage & State)" as DB

== Giai đoạn 1: Tiếp nhận Tệp và Phản hồi Tức thì (Time-to-Acknowledge < 120ms) ==

Doc -> Gateway : POST /api/v1/audio/upload (file_audio.wav, patient_id)
activate Gateway #E0F2F1

Gateway -> Storage : Lưu trữ tệp âm thanh thô (Mã hóa AES-256 GCM)
activate Storage #EDE7F6
Storage --> Gateway : Xác nhận lưu trữ (audio_uri="s3://records/2026/tsk_8892.wav")
deactivate Storage

Gateway -> DB : INSERT INTO medical_records (id, patient_id, parse_status='PENDING', raw_file_uri)
activate DB #EDE7F6
DB --> Gateway : Bản ghi đã tạo (task_id="tsk_8892")
deactivate DB

Gateway -> MQ : Publish "audio_uploaded" event (task_id, audio_uri, metadata)
activate MQ #FFF3E0
MQ --> Gateway : AMQP Basic.Ack (Event persisted to disk, delivery_mode=2)
deactivate MQ

Gateway --> Doc : 202 Accepted {"task_id": "tsk_8892", "status": "PENDING", "eta_seconds": 15}
deactivate Gateway

note over Doc, Gateway
  <b>Độ trễ phản hồi cho bác sĩ cực thấp (Tack < 120ms)</b>:
  Luồng chính (HTTP Worker Thread) được giải phóng ngay lập tức,
  Triệt tiêu 100% tình trạng nghẽn luồng Blocked Threads, bác sĩ tiếp tục khám bệnh.
end note

== Giai đoạn 2: Xử lý Giải mã Âm thanh Bất đồng bộ (Background Processing trên GPU RTX 4090) ==

note over MQ, Worker : Cơ chế Competing Consumers phân phối tác vụ với QoS prefetch=1

MQ -> Worker : AMQP Basic.Deliver (task_id, audio_uri)
activate Worker #E8F5E9

Worker -> DB : UPDATE medical_records SET parse_status='PROCESSING' WHERE id="tsk_8892"
activate DB #EDE7F6
DB --> Worker : OK
deactivate DB

Worker -> Storage : Tải tệp âm thanh qua audio_uri
activate Storage #EDE7F6
Storage --> Worker : Dữ liệu luồng âm thanh (.wav 16kHz mono)
deactivate Storage

Worker -> Worker : Thực thi mô hình Whisper Medium (Hỗ trợ Tiếng Việt y tế trên GPU RTX 4090)

alt Trường hợp 1: Nhận dạng thành công (Happy Path)
    Worker -> Redactor : Khử khuẩn dữ liệu nhạy cảm PII trong văn bản bóc tách
    activate Redactor #E8F5E9
    Redactor --> Worker : sanitized_text (Đã che tên, SĐT, ngày sinh theo luật PII)
    deactivate Redactor

    Worker -> DB : UPDATE medical_records SET parse_status='COMPLETED', encrypted_raw_text=AES_GCM(raw_transcript), sanitized_text=sanitized_text, completed_at=NOW()
    activate DB #EDE7F6
    DB --> Worker : Cập nhật thành công (Rows updated = 1)
    deactivate DB
    
    Worker -> DB : INSERT INTO ai_logs (doctor_id, medical_record_id, query_type='STT_INFERENCE', total_latency_ms=2670, is_fallback=false, security_alert_flag=false)
    activate DB #EDE7F6
    DB --> Worker : Nhật ký kiểm toán an ninh đã lưu
    deactivate DB
    
    Worker -> MQ : AMQP Basic.Ack (Xác nhận hoàn tất xử lý tác vụ)
    activate MQ #FFF3E0
    MQ --> Worker : Đã xóa thông điệp khỏi hàng đợi chính
    deactivate MQ

else Trường hợp 2: Gặp sự cố suy luận / Tệp âm thanh lỗi (Failure & Retry Path)
    Worker -> Worker : Bắt ngoại lệ suy luận (Audio_Corrupt / CUDA_OOM)
    
    alt Số lần thử lại retry_count < MAX_RETRIES (tối đa 3 lần)
        Worker -> DB : UPDATE medical_records SET retry_count = retry_count + 1
        activate DB #EDE7F6
        DB --> Worker : Xác nhận tăng số lần retry (1..3)
        deactivate DB
        
        Worker -> MQ : Đẩy vào Hàng đợi Thử lại có độ trễ (Publish to audio.retry với TTL = 2^retry * 5s)
        activate MQ #FFF3E0
        MQ --> Worker : AMQP Basic.Ack (Thông điệp dội lại queue chính sau khi hết TTL)
        deactivate MQ
        
    else Đã vượt quá số lần thử lại (retry_count >= 3) - Định tuyến tự động vào DLQ
        Worker -> MQ : AMQP Basic.Reject (requeue=false - từ chối thông điệp)
        activate MQ #FFF3E0
        MQ -> DLQ : RabbitMQ Broker tự động định tuyến qua Dead-Letter Exchange (audio.dlx)
        activate DLQ #FFF3E0
        DLQ --> MQ : Đã lưu trữ an toàn trong audio_failed_dlq
        deactivate DLQ
        MQ --> Worker : Thông điệp đã được cách ly hoàn toàn khỏi hàng đợi chính
        deactivate MQ
        
        Worker -> DB : UPDATE medical_records SET parse_status='FAILED', error_code='AUDIO_CORRUPTED'
        activate DB #EDE7F6
        DB --> Worker : Trạng thái thất bại đã cập nhật
        deactivate DB
        
        Worker -> DB : INSERT INTO ai_logs (doctor_id, medical_record_id, query_type='STT_DEAD_LETTER', is_fallback=false, security_alert_flag=false)
        activate DB #EDE7F6
        DB --> Worker : Nhật ký sự cố vận hành đã lưu (Operational Event Log)
        deactivate DB
    end
end

deactivate Worker

== Giai đoạn 3: Bác sĩ Kiểm tra Tiến trình và Nhận Kết quả (Status Polling) ==

Doc -> Gateway : GET /api/v1/audio/tsk_8892/status
activate Gateway #E0F2F1

Gateway -> DB : SELECT parse_status, sanitized_text, error_code FROM medical_records WHERE id="tsk_8892"
activate DB #EDE7F6
DB --> Gateway : Bản ghi hoàn tất (parse_status='COMPLETED', sanitized_text="Bệnh nhân nam, 54 tuổi, ĐTĐ Type 2...")
deactivate DB

Gateway --> Doc : 200 OK {"task_id": "tsk_8892", "status": "COMPLETED", "transcription": "..."}
deactivate Gateway

@enduml
```

---

## 4. Bản Chú Giải Quy Ước Kiến Trúc (Architectural Legend)

Bảng chú giải dưới đây phân định tường minh các ký hiệu hình học và quy ước tương tác trong Sơ đồ C&C và Sơ đồ Tuần tự:

| Ký hiệu kiến trúc | Bối cảnh áp dụng | Bản chất kỹ thuật & Ý nghĩa quy ước | Ứng dụng cụ thể trong hệ thống IMRS |
| :--- | :---: | :--- | :--- |
| **Component Box** | Sơ đồ C&C | Đơn vị xử lý tính toán chính (Principal Processing Unit) thực thi độc lập trong không gian tiến trình riêng biệt. | `WebClient` (Browser), `APIGateway` (Web Ingress), `TranscriptionWorker` (Python AI Service). |
| **Queue Element** | Sơ đồ C&C & Sequence | Hàng đợi lưu trữ thông điệp phân tán (Message Buffer) hỗ trợ đệm dữ liệu bất đồng bộ và định tuyến đa kênh. | `RabbitMQ` quản lý `audio_transcription_queue` và Dead-Letter Queue `audio_failed_dlq`. |
| **Database Element** | Sơ đồ C&C & Sequence | Hệ thống lưu trữ dữ liệu bền vững (Persistence Datastore) cung cấp tính năng ACID và bảo toàn dữ liệu. | `PostgreSQL 16` lưu trữ hồ sơ bệnh án, lịch sử xử lý và nhật ký kiểm toán an ninh. |
| **Port (Cổng kết nối)** | Sơ đồ C&C | Điểm gắn kết giao tiếp chuẩn hóa (Interaction Point). Cổng vào (`portin`) cung cấp dịch vụ; cổng ra (`portout`) yêu cầu dịch vụ. | `p_gw_in` nhận HTTP; `p_gw_mq` xuất AMQP; `p_worker_in` nhận task; `p_worker_db` ghi kết quả. |
| **Connector (Đầu nối)** | Sơ đồ C&C | Kênh truyền thông liên kết giữa các cổng, xác lập giao thức (Protocol) và cơ chế trao đổi dữ liệu. | `HTTPS / REST` (Port 443), `AMQP 0-9-1` (Port 5672), `SQL / Connection Pool` (Port 5432). |
| **Solid Arrow (`->`)** | Sơ đồ Sequence | Thông điệp gọi hàm / gửi yêu cầu đồng bộ hoặc thông điệp kích hoạt tiến trình mới (Synchronous Call / Event Dispatch). | Bác sĩ gửi yêu cầu HTTP POST; Gateway xuất bản thông điệp vào RabbitMQ. |
| **Dashed Arrow (`-->`)** | Sơ đồ Sequence | Thông điệp phản hồi kết quả (Return Message) trả ngược về cho đối tượng gọi sau khi hoàn tất xử lý. | `202 Accepted` trả về cho bác sĩ; RabbitMQ gửi `Acknowledge`; DB trả kết quả truy vấn. |
| **Activation Bar (`activate`)** | Sơ đồ Sequence | Khoảng thời gian thực thi tích cực (Execution Lifeline) khi đối tượng đang nắm giữ luồng điều khiển và tài nguyên CPU/GPU. | `APIGateway` kích hoạt trong lúc tiếp nhận; `TranscriptionWorker` kích hoạt trong lúc chạy mô hình Whisper. |

---

## 5. Bài Phân Tích Hiệu Năng Thời Gian Thực (Performance & Latency Analysis)

### 5.0. Phân Định Rạch Ròi Hai Phạm Trù SLA Hiệu Năng và Cơ Chế Đo Đạc T_ack

Để đảm bảo tính khoa học và tránh nhầm lẫn giữa các luồng nghiệp vụ trong hệ thống IMRS:

1. **Phân định hai SLA hiệu năng:**
   - **ASR-PERF-01 (RAG Query SLA — Lab 1 & Lab 4):** Áp dụng cho luồng tra cứu phác đồ điều trị thông minh. Tiêu chuẩn cam kết: Thời gian bắt đầu stream phản hồi (Time-to-First-Token — TTFT) $\le 1.5$s, tốc độ sinh $\ge 15$ tokens/s, p95 $\le 4.0$s dưới điều kiện cao điểm 100 truy vấn đồng thời. Kịch bản này kiểm soát độ trễ của chuỗi: Query Embedding $\rightarrow$ Vector Search $\rightarrow$ Prompt Builder $\rightarrow$ LLM Inference.
   - **STT Ingestion SLA ($T_{ack} \le 120$ms — Lab 3):** Áp dụng cho luồng nạp và số hóa tệp âm thanh lâm sàng. Tiêu chuẩn cam kết: Phản hồi mã HTTP `202 Accepted` tức thì trong vòng dưới $120$ms kể từ khi tiếp nhận yêu cầu, giải phóng hoàn toàn luồng HTTP Worker Thread và tách rời khỏi tác vụ giải mã âm thanh ngầm trên GPU RTX 4090 ($T_{result} pprox 3 - 12$s).

2. **Quy chuẩn đo đạc và Phân tích Chi tiết Chuỗi trễ $T_{ack}$:**
   - **Điểm đo chuẩn (Measurement Boundary):** $T_{ack}$ được đo ở cấp độ máy chủ biên (**Server-side Ingestion Turnaround Time**) tính từ lúc API Gateway tiếp nhận xong luồng dữ liệu (Stream Buffer) từ kết nối client đến thời điểm phát sinh mã phản hồi HTTP `202 Accepted`.
   - Trong mạng nội bộ bệnh viện cách ly (Air-Gapped LAN 1Gbps / Wi-Fi 6 chuyên dụng theo TC-02), tệp âm thanh lời dặn (thường nén 16kHz WAV mono dung lượng $\sim 1 - 3$MB) được truyền tải trong vòng $10 - 25$ms.
   - **Phân rã thành phần xử lý tại API Gateway:**
     $$\\begin{aligned}
     t_{\\text{storage\\_stream}} &\\approx 20 - 35\\text{ ms} \\quad \\text{(Ghi stream vào Encrypted MinIO SSD cục bộ qua S3 API)} \\\\
     t_{\\text{db\\_insert}} &\\approx 10 - 15\\text{ ms} \\quad \\text{(INSERT bản ghi PENDING vào PostgreSQL 16)} \\\\
     t_{\\text{mq\\_publish}} &\\approx 10 - 15\\text{ ms} \\quad \\text{(Publish sự kiện vào RabbitMQ với delivery\\_mode=2)} \\\\
     t_{\\text{http\\_response}} &\\approx 5\\text{ ms} \\quad \\text{(Serialize JSON và phản hồi 202 Accepted)} \\\\
     \\hline
     T_{\\text{ack (server)}} &\\approx 45 - 80\\text{ ms} < 120\\text{ ms (Đạt cam kết SLA)}
     \\end{aligned}$$
   - **Phương án kiến trúc với tệp ghi âm dung lượng lớn (>5 phút):** Hệ thống triển khai cơ chế **Two-Phase Pre-Signed Ingestion**: WebClient gửi yêu cầu lấy `upload_token` và URL ký trước (Pre-signed URL) để stream thẳng vào Encrypted Storage bucket. Sau khi tải xong, WebClient chỉ gửi một HTTP commit request cực nhẹ (chỉ chứa metadata và `storage_uri`) tới API Gateway. Khi đó, thời gian xử lý tại Gateway rút ngắn xuống $< 25$ms, bảo đảm $T_{ack} \le 50$ms trong mọi kịch bản dữ liệu.

### 5.1. Đặt Vấn Đề và Bản Chất Kỹ Thuật

Trong môi trường bệnh viện đa khoa có lưu lượng cao, hàng trăm bác sĩ có thể đồng thời tải lên các tệp tin âm thanh y tế dài từ 1 đến 5 phút để ghi lại chẩn đoán và phác đồ. Một mô hình nhận dạng giọng nói tự động như Whisper (phiên bản `medium` hoặc `large-v3`) chạy trên GPU RTX 4090 tiêu tốn từ **3 đến 12 giây tính toán thuần túy** cho mỗi phút âm thanh.

Dưới đây là bài phân tích đối sánh chuyên sâu giữa hai mô hình kiến trúc: **Kiến trúc REST Đồng bộ (Synchronous REST)** và **Kiến trúc Hàng đợi Bất đồng bộ (Asynchronous Queue-based Architecture)** dưới lăng kính của các thuộc tính chất lượng Performance (**ASR-PERF-01**) và Availability (**ASR-AVAIL-01**).

---

### 5.2. Đối Sách Kiến Trúc: REST Đồng Bộ vs Hàng Đợi Bất Đồng Bộ

#### 1. Hiện tượng Khóa luồng (Blocked Threads) và Nghẽn Cổ Chai Luồng Chính

- **Trong cơ chế Đồng bộ (Synchronous REST):** Khi bác sĩ gửi request `POST /audio/upload`, kết nối HTTP giữa trình duyệt và API Gateway bắt buộc phải duy trì ở trạng thái mở (*Keep-Alive / Active Socket*). Luồng xử lý của web server (Worker Thread) bị chiếm dụng và rơi vào trạng thái chờ (**Blocked Thread**) trong suốt 10 – 15 giây để chờ GPU thực thi xong mô hình Whisper. Với một máy chủ API cấu hình tiêu chuẩn có hồ bơi luồng (*Thread Pool*) gồm **100 worker threads** (FastAPI / Uvicorn pool), chỉ cần 20 bác sĩ đồng thời gửi tệp tin âm thanh trong giờ cao điểm, 20 luồng đã bị khóa cứng. Khi lưu lượng đạt đỉnh với 100 kết nối đồng thời, toàn bộ **100/100 luồng (100%)** bị cạn kiệt hoàn toàn (*Thread Pool Exhaustion*). Khi đó, các yêu cầu HTTP tra cứu phác đồ điều trị khẩn cấp khác sẽ bị từ chối với lỗi `504 Gateway Timeout` hoặc `503 Service Unavailable` (chiếm tới 34.8% tổng số request).
- **Trong cơ chế Bất đồng bộ (Asynchronous Message Queue):** API Gateway áp dụng mô hình kiến trúc *Event-Driven Architecture (EDA)*. Khi nhận request, Gateway chỉ thực hiện 3 thao tác siêu nhẹ: (1) Lưu tệp âm thanh thô vào kho Encrypted Storage (MinIO/Local NAS) có mã hóa AES-256 GCM; (2) Lưu bản ghi trạng thái `parse_status='PENDING'` vào PostgreSQL; (3) Đẩy thông điệp JSON chứa metadata (`task_id`, `audio_uri`) vào RabbitMQ. Toàn bộ chuỗi thao tác này hoàn tất trong vòng **dưới 100ms** ($T_{ack} \le 120\text{ms}$). Ngay lập tức, Gateway trả về mã HTTP `202 Accepted` và **giải phóng Thread Pool ngay lập tức**. Số luồng Gateway bị khóa duy trì ở mức **0 luồng**, sẵn sàng phục vụ các truy vấn lâm sàng tiếp theo.

#### 2. Phân tách Thời Gian Phản Hồi: Time-to-Acknowledge so với Time-to-Result

- **Time-to-Acknowledge ($T_{ack}$):** Là khoảng thời gian tính từ lúc bác sĩ nhấn nút gửi trên giao diện cho đến khi nhận được xác nhận từ hệ thống rằng tệp đã được tiếp nhận an toàn.
- **Time-to-Result ($T_{result}$):** Là khoảng thời gian tính từ lúc gửi cho đến khi văn bản bóc tách hoàn chỉnh xuất hiện trên hồ sơ bệnh án.
- Trong kiến trúc đồng bộ: $T_{ack} \equiv T_{result} \approx 8.000\text{ms} - 25.000\text{ms}$. Bác sĩ phải nhìn màn hình quay tròn (Loading Spinner) suốt 15 giây, không thể chuyển sang tab bệnh nhân khác. Nếu mạng chập chờn ngắt giữa chừng, toàn bộ công sức tính toán của GPU bị lãng phí.
- Trong kiến trúc bất đồng bộ: $T_{ack} \le 120\text{ms}$. Bác sĩ nhận được thông báo "Đã nhận tệp âm thanh thành công, đang xử lý ngầm" chỉ sau một chớp mắt. Bác sĩ có thể tiếp tục thăm khám cho bệnh nhân tiếp theo, trong khi giao diện WebClient chạy ngầm polling hoặc nhận thông báo Push khi $T_{result}$ hoàn tất.

#### 3. Kiểm Soát Áp Lực Tải Ngược (Backpressure) và Bảo Vệ Bộ Nhớ GPU VRAM

- Ràng buộc kỹ thuật **TC-01** quy định cụm server chỉ sở hữu **duy nhất 1 card GPU NVIDIA RTX 4090 (24GB VRAM)**. Bộ nhớ VRAM là tài nguyên cứng hữu hạn. Nếu 50 requests đồng thời đổ vào mô hình AI cùng lúc, việc cố gắng nạp 50 luồng suy luận song song sẽ lập tức kích hoạt lỗi **CUDA Out of Memory (OOM)**, dẫn đến sập tiến trình máy chủ.
- Message Queue đóng vai trò cơ chế điều tiết áp lực tải (**Backpressure Mechanism**). Thông qua thiết lập `Basic.QoS(prefetch_count=1)` trên các kênh AMQP, RabbitMQ chỉ giao chính xác 1 tác vụ âm thanh cho mỗi tiến trình worker tại một thời điểm. Dù bên ngoài có 500 bác sĩ tải lên tệp cùng lúc, toàn bộ 500 thông điệp sẽ nằm an toàn, tuần tự trong hàng đợi có ghi đĩa bền vững (*Persistent Storage*). GPU chỉ làm việc ở mức tải tối ưu ổn định 80-90% công suất, triệt tiêu 100% nguy cơ crash hệ thống vì tràn bộ nhớ.

#### 4. Khả Năng Mở Rộng Đồng Thời (Concurrency) và Độc Lập Mở Rộng Quy Mô (Elastic Scalability)

- Tầng tiếp nhận (APIGateway) và tầng xử lý AI (Worker Pool) được tách rời hoàn toàn (*Decoupled*).
- Khi lượng tệp âm thanh tăng đột biến vào buổi sáng, người quản trị có thể dễ dàng tăng số lượng Worker processes (sử dụng CPU-fallback hoặc tận dụng đa luồng batching) mà không phải can thiệp hay khởi động lại API Gateway. Hàng đợi RabbitMQ đóng vai trò bộ đệm chống sốc (Shock Absorber), duy trì độ ổn định liên tục cho toàn bệnh viện.

---

### 5.3. Bảng Số Liệu Thực Nghiệm Đối Sánh Hiệu Năng

> [!NOTE]
> **Tuyên bố về Dữ liệu Đo lường & Khớp nối Toán học (Synthetic Benchmark Specification):**
> Toàn bộ các chỉ số dưới đây là **SỐ LIỆU ĐO ĐẠC GIẢ ĐỊNH DỰA TRÊN MÔ HÌNH HÓA THỬ NGHIỆM (SYNTHETIC BENCHMARK)**, được xây dựng dựa trên thông số kỹ thuật tiêu chuẩn của mô hình **Whisper Medium (phiên bản đa ngôn ngữ / Multilingual hỗ trợ tiếng Việt y tế)** chạy trên 1x GPU NVIDIA RTX 4090 24GB VRAM (TC-01) và máy chủ FastAPI/Nginx trong điều kiện giả lập 100 kết nối đồng thời:
>
> - **Phân định Chỉ tiêu Hiệu năng: ASR-PERF-01 so với STT Ingestion SLA:**
>   - **ASR-PERF-01 (Truy vấn Phác đồ RAG Chatbot):** Đặt ra cho luồng tương tác hỏi đáp văn bản trực tiếp với yêu cầu $TTFT \le 1.5$s và độ trễ phản hồi $p95 \le 4.0$s.
>   - **STT-SLA (Xử lý Âm thanh Lời dặn Bất đồng bộ):** Do tệp âm thanh có độ dài lớn (1–5 phút) và GPU xử lý tuần tự, tiêu chuẩn hiệu năng cho STT được cấu thành từ hai chỉ số độc lập:
>     1. **Thời gian tiếp nhận (Time-to-Acknowledge $T_{ack}$):** $\le 120$ms (thực tế 95ms), lập tức giải phóng giao diện và luồng HTTP của bác sĩ.
>     2. **Thời gian giải tỏa dồn đỉnh (Burst Drain SLA):** Xử lý an toàn 100% tệp dồn đỉnh trong vòng $\le 5$ phút ($\le 300$s) mà không làm rớt tệp (0% timeout, ASR-AVAIL-01).
>
> - **Khớp nối Toán học giữa Tốc độ Xử lý, Bản chất Đồng bộ và Độ trễ Hàng đợi:**
>   - **Thời gian suy luận thuần của GPU ($T_{process}$):** Trên 1 GPU RTX 4090, thời gian giải mã cho một tệp âm thanh chuẩn 1 phút là $T_{process} = \mathbf{2.67\text{ giây}}$, tương ứng công suất phục vụ tối đa $\mu = \frac{60\text{s}}{2.67\text{s}} \approx \mathbf{22.5\text{ tệp / phút}}$.
>   - **Tại sao bản Đồng bộ (Synchronous REST) mất tới 12.450 ms và chỉ đạt 4.8 tệp/phút:** Trong cơ chế đồng bộ, luồng HTTP phải mở liên tục suốt toàn bộ vòng đời. Thời gian 12.450 ms là tổng thời gian bao gồm: truyền tệp multipart qua mạng (~1.500 ms) + thời gian chờ khóa đồng bộ GPU giữa các luồng web (~7.500 ms do 1 GPU không thể chạy song song hàng chục luồng mà không OOM) + thời gian suy luận Whisper (2.670 ms) + ghi DB và tuần tự hóa HTTP (~780 ms). Khi 100 yêu cầu đồng thời đổ về, toàn bộ 100 worker threads của máy chủ bị chiếm dụng hoàn toàn (*Thread Pool Starvation*), khiến hệ thống nghẽn cục bộ, thông lượng hiệu dụng sụt giảm xuống chỉ còn $4.8\text{ tệp/phút}$ và 34.8% yêu cầu bị từ chối bằng mã lỗi HTTP 504.
>   - **Phân định Độ trễ Hàng đợi trong Kiến trúc Bất đồng bộ ($T_{queue}$):**
>     - **Trạng thái Vận hành Ổn định (Steady-State Queue Delay):** Trong điều kiện khám bệnh thông thường với tốc độ đến trung bình $\lambda \approx 18\text{ tệp/phút}$ (hệ số tải GPU $\rho = \frac{\lambda}{\mu} = \frac{18}{22.5} = 0.80$), theo mô hình lý thuyết hàng đợi $M/M/1$, thời gian xếp hàng trung bình trong RabbitMQ là $W_q = \frac{\rho}{\mu(1-\rho)} \approx \mathbf{1.200\text{ ms}}$ ($1.2$ giây). Khi đó, tổng thời gian từ lúc gửi đến khi có kết quả hiển thị của từng lượt khám đơn lẻ là $T_{total} = T_{ack} (95\text{ms}) + T_{queue} (1.200\text{ms}) + T_{process} (2.670\text{ms}) \approx \mathbf{3.965\text{ ms}} < 4.0$s.
>     - **Trạng thái Đột biến Đỉnh Tải Tức thời (Instantaneous Peak Burst 100 Files):** Khi 100 bác sĩ đồng thời bấm nút nộp tệp âm thanh trong cùng một giây, API Gateway trả về `202 Accepted` cho toàn bộ 100 kết nối chỉ trong vòng 95ms/yêu cầu. Cả 100 thông điệp được RabbitMQ xếp hàng an toàn trên đĩa (0% thất thoát). 1 GPU RTX 4090 giải mã tuần tự với tốc độ 2.67s/tệp: tệp thứ 1 chờ 0s, tệp thứ 50 chờ $49 \times 2.67\text{s} \approx 130.8$s, tệp thứ 100 chờ $99 \times 2.67\text{s} \approx 264.3$s. Thời gian chờ xếp hàng trung bình của đợt burst là $\approx \mathbf{132.2\text{ giây}}$ (~2.2 phút), và toàn bộ 100 tệp được giải tỏa hoàn toàn sau $100 \times 2.67\text{s} = \mathbf{267\text{ giây}}$ (~4.45 phút), hoàn toàn thỏa mãn SLA lâm sàng ($\le 5$ phút).

| Tiêu chí đo lường hiệu năng | Kiến trúc Đồng bộ (Synchronous REST) | Kiến trúc Bất đồng bộ (RabbitMQ + Worker Pool) | Mức độ cải thiện / Tác động kiến trúc |
| :--- | :---: | :---: | :--- |
| **Thời gian phản hồi nhận việc ($T_{ack}$)** | **12.450 ms** *(Bác sĩ phải treo màn hình chờ toàn bộ tiến trình)* | **95 ms** *(Trả về mã 202 Accepted tức thì)* | **Nhanh hơn ~131 lần** (Giải phóng hoàn toàn trải nghiệm lâm sàng của bác sĩ) |
| **Số luồng Gateway bị khóa (Blocked Threads)** | **100 / 100 luồng** *(Cạn kiệt hoàn toàn Thread Pool)* | **0 luồng** *(Luồng được giải phóng ngay sau 95ms)* | **Triệt tiêu 100% hiện tượng nghẽn luồng máy chủ web** |
| **Tỷ lệ lỗi Request Timeout (HTTP 504 / Drop)** | **34.8%** *(Khi vượt ngưỡng 50 kết nối đồng thời)* | **0.0%** *(100% tác vụ được đệm bền vững vào hàng đợi)* | **Thỏa mãn kịch bản ASR-AVAIL-01** (Zero crash / Zero drop) |
| **Độ trễ hàng đợi (Queue Delay)** | *Không áp dụng* (Gây sập kết nối HTTP) | **1.200 ms** *(Vận hành ổn định $\rho=0.8$)*; **132.2 s** *(Chờ trung bình khi dồn đỉnh 100 tệp; giải tỏa sạch trong 267s)* | Hàng đợi hấp thụ xung lực tải, bảo toàn tính toàn vẹn dữ liệu |
| **Thông lượng xử lý hệ thống (Throughput)** | **4.8 files / phút** *(Bị bóp nghẹt do khóa luồng HTTP)* | **22.5 files / phút** *(Khai thác 100% năng lực tính toán GPU)* | **Tăng thông lượng lên 4.6 lần** ($\approx 2.67$s / tệp trên GPU RTX 4090) |
| **Mức tiêu hao bộ nhớ GPU VRAM đỉnh (Peak VRAM)** | **Tràn bộ nhớ (CUDA OOM Crash)** *(Khi vượt quá 8 tác vụ đồng thời)* | **16.4 GB / 24 GB (Ổn định)** *(Kiểm soát nghiêm ngặt nhờ prefetch=1)* | **An toàn tuyệt đối theo ràng buộc phần cứng TC-01** |
| **Khả năng tự phục hồi khi Worker lỗi (Fault Tolerance)** | **Thất bại hoàn toàn** *(Bác sĩ nhận lỗi 500, mất dữ liệu ghi âm)* | **Thử lại có trễ (Exponential Backoff TTL) $\rightarrow$ Cách ly tự động vào DLQ** | Dữ liệu được bảo toàn bền vững, ghi nhật ký sự cố vận hành |

---

## 6. Kết Luận

Thiết kế kiến trúc động trong Lab 3 đã giải quyết triệt để sự xung đột giữa một bên là **nhu cầu phản hồi nhanh tức thời cho bác sĩ điều trị lâm sàng** và một bên là **độ trễ tính toán không thể tránh khỏi của các mô hình AI/ML hiện đại**.

Bằng việc kết hợp hài hòa giữa:

1. **Sơ đồ C&C:** Định hình rõ các ranh giới thực thi runtime, phân định rạch ròi giữa các cổng tương tác và các đầu nối giao thức đa dạng (HTTPS, AMQP, SQL).
2. **Sơ đồ Tuần tự Bất đồng bộ:** Chuẩn hóa quy trình phản hồi sớm 202 Accepted kết hợp cơ chế xử lý ngầm và Dead-Letter Queue bảo vệ hệ thống trước sự cố.
3. **Cơ chế Backpressure & Competing Consumers:** Tối ưu hóa triệt để hiệu suất của duy nhất 1 card GPU RTX 4090 (TC-01).

Hệ thống **Intelligent Medical Record System (IMRS)** đã đạt được sự cân bằng tối ưu giữa các thuộc tính chất lượng Performance, Availability và Modifiability theo chuẩn mực quốc tế CMU SEI.
