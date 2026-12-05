# BÁO CÁO THỰC HÀNH LAB 2: STATIC STRUCTURAL MODELING

## THIẾT KẾ KIẾN TRÚC TĨNH PHÂN LỚP VÀ MÔ ĐUN VỚI PLANTUML

- **Môn học:** CMU-SE 403 - Kiến trúc và Thiết kế Phần mềm (Tích hợp AI/ML)
- **Hệ thống mục tiêu:** Intelligent Medical Record System (IMRS) - Hệ thống Bệnh án Thông minh
- **Sinh viên thực hiện:** Nguyễn Văn Chinh (Mã số: 29211165254)
- **Tập tin báo cáo chính:** `LAB2/LAB2_DIAGRAMS.md`
- **Tệp dự án ArchitectureStudio dùng chung:** [`../LAB.asproj`](../LAB.asproj) (Bản sao: [`../LAB.asproject`](../LAB.asproject))
- **Mục tiêu học tập (CLO Mapped):** CLO.3 — Sinh viên làm quen và làm chủ công cụ viết biểu đồ bằng mã nguồn (PlantUML); thiết kế cấu trúc phân rã module tĩnh (Decomposition View) và phân lớp (Layered View); thiết kế kiến trúc dữ liệu tĩnh (Data Model / ERD).

---

## MỤC LỤC BÁO CÁO

1. [Nhiệm vụ 1: Thiết kế Sơ đồ Phân lớp Hệ thống (Layered View)](#1-nhiệm-vụ-1-thiết-kế-sơ-đồ-phân-lớp-hệ-thống-layered-view)
   - 1.1. Cấu trúc 4 tầng và trách nhiệm các thành phần
   - 1.2. Nguyên tắc phân lớp một chiều (Strict Downward Layering)
   - 1.3. Hình ảnh kết xuất sơ đồ phân lớp
   - 1.4. Mã nguồn PlantUML của Sơ đồ Phân lớp (`layered_view.puml`)
2. [Nhiệm vụ 2: Thiết kế Sơ đồ Lớp Tĩnh (Static Class Diagram)](#2-nhiệm-vụ-2-thiết-kế-sơ-đồ-lớp-tĩnh-static-class-diagram)
   - 2.1. Phân tích thiết kế phân hệ xử lý bệnh án `RecordParser`
   - 2.2. Chi tiết thuộc tính, phương thức và bội số quan hệ (Multiplicities)
   - 2.3. Hình ảnh kết xuất Class Diagram
   - 2.4. Mã nguồn PlantUML của Class Diagram (`class_diagram.puml`)
3. [Nhiệm vụ 3: Thiết kế Mô hình Thực thể Dữ liệu Tĩnh (Data Model)](#3-nhiệm-vụ-3-thiết-kế-mô-hình-thực-thể-dữ-liệu-tĩnh-data-model)
   - 3.1. Đặc tả các thực thể nghiệp vụ và ràng buộc PII
   - 3.2. Mối liên kết khóa chính (PK), khóa ngoại (FK) và bội số quan hệ
   - 3.3. Hình ảnh kết xuất Data Model (ERD)
   - 3.4. Mã nguồn PlantUML của Data Model (`data_model.puml`)
4. [Bản Chú Giải Quy Ước Đường Nối (Architectural Legend)](#4-bản-chú-giải-quy-ước-đường-nối-architectural-legend)
5. [Thuyết Minh Giải Trình Kiến Trúc Tĩnh (Modifiability Rationale)](#5-thuyết-minh-giải-trình-kiến-trúc-tĩnh-modifiability-rationale)

---

## 1. Nhiệm vụ 1: Thiết kế Sơ đồ Phân lớp Hệ thống (Layered View)

### 1.1. Cấu trúc 4 tầng và trách nhiệm các thành phần

Theo yêu cầu chuẩn hóa kiến trúc cho hệ thống **Intelligent Medical Record System (IMRS)**, cấu trúc hệ thống được phân rã thành 4 tầng tĩnh độc lập (Decomposition & Layered View):

1. **Presentation Layer (Tầng Trình diễn):**
   - `WebUIController`: Tiếp nhận các yêu cầu HTTP/REST từ trình duyệt của Bác sĩ và Quản trị viên, thực hiện xác thực phiên người dùng, thẩm định dữ liệu đầu vào (Input Validation), điều hướng và stream phản hồi tra cứu về giao diện người dùng.
   - `SpeechInterface`: Tiếp nhận các tệp âm thanh ghi âm lời dặn lâm sàng từ bác sĩ, thực hiện tiền xử lý và chuyển giao cho worker Speech-to-Text (STT) ngầm để giải mã trước khi gửi sang tầng nghiệp vụ.

2. **Business Logic Layer (Tầng Nghiệp vụ):**
   - `RecordParser`: Module lõi chịu trách nhiệm bóc tách cấu trúc tệp bệnh án (PDF scan, ảnh chụp đơn thuốc), trích xuất các thực thể y khoa (NER - Named Entity Recognition) gồm tên bệnh, hoạt chất thuốc, liều dùng và triệu chứng lâm sàng.
   - `PIIRedactor`: Thành phần bắt buộc thực thi ràng buộc an toàn dữ liệu y tế (TC-02 và ASR-SEC-01). Module này quét và khử định danh toàn bộ thông tin cá nhân nhạy cảm (PII: tên, số điện thoại, CMND/CCCD, địa chỉ chi tiết) trước khi dữ liệu được chuyển đến mô hình AI hoặc ghi log.
   - `QueryOrchestrator`: Bộ điều phối nghiệp vụ hỏi đáp phác đồ điều trị thông minh (RAG Query Orchestration). Tiếp nhận câu hỏi lâm sàng của bác sĩ, phối hợp cùng `VectorDBConnector` để tìm kiếm tài liệu tương đồng và gửi ngữ cảnh an toàn sang mô hình LLM nội bộ (chạy trên 1 GPU RTX 4090 theo TC-01).

3. **Persistence Layer (Tầng Truy cập Dữ liệu / Data Access):**
   - `RelationalDBConnector`: Cung cấp giao diện trừu tượng Data Access Object (DAO) / Repository pattern cho cơ sở dữ liệu quan hệ, quản lý kết nối (Connection Pooling), điều phối giao dịch (Transactions) và thực thi các thao tác CRUD đối với hồ sơ bệnh án, thực thể NER và nhật ký kiểm toán.
   - `VectorDBConnector`: Trừu tượng hóa các thao tác với kho lưu trữ vector ngữ nghĩa. Cung cấp API chuyên dụng cho việc tra cứu tương đồng Cosine (Cosine Similarity Search), lọc siêu dữ liệu theo phân quyền (`allowed_role`), và đồng bộ vector nhúng của 5.000 tài liệu phác đồ.

4. **Database Layer (Tầng Cơ sở Dữ liệu):**
   - `PostgreSQL 16`: Hệ quản trị CSDL quan hệ lưu trữ bền vững dữ liệu có cấu trúc của bệnh nhân, bệnh án, danh mục thực thể NER, tài khoản bác sĩ và toàn bộ nhật ký an ninh (Audit Logs).
   - `Qdrant 1.9`: Vector Database chuyên dụng mã nguồn mở lưu trữ các vector nhúng ngữ nghĩa (embeddings) phục vụ thuật toán tìm kiếm phác đồ RAG với độ trễ thấp.

### 1.2. Nguyên tắc phân lớp một chiều (Strict Downward Layering)

Kiến trúc phân lớp của IMRS tuân thủ nghiêm ngặt mô hình **Strict Closed Layering**:

- **Giao tiếp một chiều tuyệt đối (`-down->`):** Mỗi tầng chỉ được phép phụ thuộc trực tiếp vào tầng kế tiếp ngay bên dưới nó. Tầng trên đóng vai trò Client sử dụng dịch vụ được công bố (Service Contract) của tầng dưới.
- **Không có phụ thuộc ngược (No Upward Dependency):** Tầng dưới tuyệt đối không import, không gọi trực tiếp và không biết đến sự tồn tại của tầng trên (ví dụ: `Database Layer` và `Persistence Layer` hoàn toàn độc lập với `Presentation Layer`).
- **Không có chu trình phụ thuộc chéo (No Cyclic Dependencies):** Không tồn tại bất kỳ vòng lặp phụ thuộc nào giữa các module xuyên tầng.
- **Quan hệ nội bộ tầng (Intra-layer Dependency `..>`):** Các thành phần trong cùng một tầng (như `RecordParser` và `QueryOrchestrator` sử dụng `PIIRedactor`) phối hợp với nhau thông qua quan hệ sử dụng dịch vụ nội bộ mà không vi phạm ranh giới phân lớp.

### 1.3. Hình ảnh kết xuất sơ đồ phân lớp

#### Bản vẽ C4 Level 3 Chuẩn hóa Figma (8K Ultra-HD & Vector SVG)

![C4 Level 3 Layered Architecture Lab 2 Ultra HD](./c4_l3_layered_architecture_lab2_ultra_hd.png)
*Hình 1a: Sơ đồ Kiến trúc Phân tầng IMRS (C4 Level 3 - Figma Canvas) — Chuẩn 8K Ultra-HD (8416x8640px), Legend 3 cột cân đối*

- **Định dạng Vector SVG:** [`c4_l3_layered_architecture_lab2.svg`](./c4_l3_layered_architecture_lab2.svg) *(Mở bằng trình duyệt, vô hạn độ phân giải zoom không vỡ nét)*
- **Định dạng Vector PDF in ấn (300 DPI):** [`c4_l3_layered_architecture_lab2_ultra_hd.pdf`](./c4_l3_layered_architecture_lab2_ultra_hd.pdf)

#### Bản vẽ PlantUML Layered View

![Layered Architectural View](./diagrams/png/layered_view.png)
*Hình 1b: Sơ đồ Phân lớp Hệ thống IMRS (Layered View - PlantUML Rendering)*

### 1.4. Mã nguồn PlantUML của Sơ đồ Phân lớp (`layered_view.puml`)

```plantuml
@startuml
skinparam linetype ortho
skinparam shadowing false
skinparam roundCorner 8
skinparam defaultFontName "Segoe UI"
skinparam defaultFontSize 11
skinparam defaultTextAlignment center

' Kéo dài các mũi tên gọi ra để đọc được hết chữ (khoảng cách rộng, chữ thoáng)
skinparam ranksep 85
skinparam nodesep 50

skinparam rectangle<<Presentation>> {
    BackgroundColor #E3F2FD
    BorderColor #1565C0
    BorderThickness 1.5
}
skinparam rectangle<<Business>> {
    BackgroundColor #E8F5E9
    BorderColor #2E7D32
    BorderThickness 1.5
}
skinparam rectangle<<Persistence>> {
    BackgroundColor #FFF3E0
    BorderColor #EF6C00
    BorderThickness 1.5
}
skinparam rectangle<<Database>> {
    BackgroundColor #EDE7F6
    BorderColor #6A1B9A
    BorderThickness 1.5
}

skinparam component {
    BackgroundColor #FFFFFF
    BorderColor #37474F
    FontStyle bold
    FontSize 11
}

skinparam database {
    BackgroundColor #FFFFFF
    BorderColor #4A148C
    FontStyle bold
    FontSize 11
}

title Sơ đồ Phân lớp Hệ thống (Layered View - Static Structural Architecture)\nHệ thống Bệnh án Thông minh (Intelligent Medical Record System - IMRS)

' ====================================================================
' CLIENT REQUEST ENTRY POINT
' ====================================================================
rectangle "<color:white><b>Bác sĩ / Nhân viên y tế (Client Requests)</b></color>\n<size:10><color:white>Tải lên hồ sơ bệnh án phi cấu trúc, ghi âm lời dặn & Gửi câu hỏi tra cứu phác đồ</color></size>" as Request #1565C0

' ====================================================================
' LAYER 1: PRESENTATION LAYER
' ====================================================================
rectangle "Presentation Layer (Tầng Trình diễn)" <<Presentation>> as L1 {
    component "<b>SpeechInterface</b>\n<size:10>(Tiếp nhận ghi âm)</size>\n<color:#FFFFFF>MMMMMMMMMMMMMMM</color>" as SpeechUI
    component "<b>WebUIController</b>\n<size:10>(Điều phối Web & REST)</size>\n<color:#FFFFFF>MMMMMMMMMMMMM</color>" as WebUI
    component "<color:#E3F2FD>MMMMMMMMMMMMM</color>" as Space1 #transparent;line:transparent
    
    SpeechUI -[hidden]right- WebUI
    WebUI -[hidden]right- Space1
}

' ====================================================================
' LAYER 2: BUSINESS LOGIC LAYER
' ====================================================================
rectangle "Business Logic Layer (Tầng Nghiệp vụ)" <<Business>> as L2 {
    component "<b>STTWorker</b>\n<size:10>(Whisper STT Engine)</size>\n<color:#FFFFFF>MMMMMMMMMM</color>" as STTWorker
    component "<b>RecordParser</b>\n<size:10>(Bóc tách & NER)</size>\n<color:#FFFFFF>MMMMMMMMMM</color>" as Parser
    component "<b>PIIRedactor</b>\n<size:10>(Khử định danh PII)</size>\n<color:#FFFFFF>MMMMMMMMMM</color>" as Redactor
    component "<b>QueryOrchestrator</b>\n<size:10>(Điều phối RAG)</size>\n<color:#FFFFFF>MMMMMMMMMM</color>" as Orchestrator
    component "<b>LocalLLMService</b>\n<size:10>(vLLM / Ollama TC-01)</size>\n<color:#FFFFFF>MMMMMMMMMM</color>" as LLMService
    
    STTWorker -[hidden]right- Parser
    Parser -[hidden]right- Redactor
    Redactor -[hidden]right- Orchestrator
    Orchestrator -[hidden]right- LLMService
}

' ====================================================================
' LAYER 3: PERSISTENCE LAYER
' ====================================================================
rectangle "Persistence Layer (Tầng Truy cập Dữ liệu)" <<Persistence>> as L3 {
    component "<b>RelationalDBConnector</b>\n<size:10>(DAO / ORM Client)</size>\n<color:#FFFFFF>MMMMMMMMMMMMMMM</color>" as RelationalConnector
    component "<b>VectorDBConnector</b>\n<size:10>(Qdrant Client SDK)</size>\n<color:#FFFFFF>MMMMMMMMMMMMM</color>" as VectorConnector
    component "<color:#FFF3E0>MMMMMMMMMMMMM</color>" as Space3 #transparent;line:transparent
    
    RelationalConnector -[hidden]right- VectorConnector
    VectorConnector -[hidden]right- Space3
}

' ====================================================================
' LAYER 4: DATABASE LAYER
' ====================================================================
rectangle "Database Layer (Tầng Cơ sở Dữ liệu)" <<Database>> as L4 {
    database "<b>PostgreSQL 16</b>\n<size:10>(Relational DB Store)</size>\n<color:#FFFFFF>MMMMMMMMMMMMMMMMM</color>" as Postgres
    database "<b>Qdrant 1.9</b>\n<size:10>(Vector DB Store)</size>\n<color:#FFFFFF>MMMMMMMMMMMMM</color>" as QdrantDB
    component "<color:#EDE7F6>MMMMMMMMMMMMMM</color>" as Space4 #transparent;line:transparent
    
    Postgres -[hidden]right- QdrantDB
    QdrantDB -[hidden]right- Space4
}

' ====================================================================
' STRUCTURAL ALIGNMENT
' ====================================================================
L1 -[hidden]down-> L2
L2 -[hidden]down-> L3
L3 -[hidden]down-> L4

' ====================================================================
' INTERACTION FLOWS & LABELS (ĐÁNH SỐ THỨ TỰ TUẦN TỰ [1] -> [9])
' ====================================================================
' Client Requests Entry
Request -down-> WebUI : [HTTPS] Tải hồ sơ bệnh án & câu hỏi
Request -down-> SpeechUI : [Audio] Tải tệp ghi âm lời dặn

' Presentation -> Business
WebUI -[norank]-> Parser : [1] Gửi tệp bệnh án cần phân tích\n(In-process Call)
WebUI -[norank]-> Orchestrator : [2] Gửi câu hỏi tra cứu phác đồ\n(REST / Dispatch)
SpeechUI -down-> STTWorker : [3a] Đẩy dữ liệu âm thanh giải mã\n(Audio Stream / Async)
STTWorker -right-> Parser : [3b] Chuyển giao văn bản bóc tách\n(Internal Call)

' Business Logic Intra-layer
Parser .right.> Redactor : <<uses>> Khử định danh PII
Orchestrator .left.> Redactor : <<uses>> Lọc PII câu hỏi
Orchestrator .right.> LLMService : [6] Prompt + Ngữ cảnh -> Sinh lời dặn\n(Local Inference API / GPU TC-01)

' Business -> Persistence
Parser -down-> RelationalConnector : [4] Lưu hồ sơ bệnh án & NER\n(DAO API)
Orchestrator -[norank]-> VectorConnector : [5] Truy vấn phác đồ tương đồng\n(Vector API)
Orchestrator -[norank]-> RelationalConnector : [7] Ghi nhật ký truy vấn an ninh & AILog\n(Audit API)

' Persistence -> Database
RelationalConnector -down-> Postgres : [8] SQL Queries / Connection Pool\n(TCP/IP Port 5432)
VectorConnector -down-> QdrantDB : [9] Cosine Search + Filter metadata\n(gRPC/REST Port 6333)

' ====================================================================
' ARCHITECTURAL LEGEND
' ====================================================================
legend bottom right
    |= Ký hiệu |= Loại quan hệ |= Ý nghĩa kiến trúc và Quy tắc phân lớp |
    | <color:#1565C0><b>Solid Arrow (-down->)</b></color> | <b>Cross-Layer Dependency</b> | Gọi phương thức một chiều từ tầng trên xuống tầng dưới liền kề. <b>Cấm gọi ngược chiều (-up->)</b>. |
    | <color:#37474F><b>Dashed Arrow (..>)</b></color> | <b>Intra-Layer Dependency</b> | Quan hệ phụ thuộc dịch vụ giữa các cấu phần trong cùng tầng nghiệp vụ (bao gồm LLM nội bộ & PII Redactor). |
    | <color:#6A1B9A><b>Database Cylinder</b></color> | <b>Storage System</b> | Hệ thống lưu trữ dữ liệu bền vững (PostgreSQL cho quan hệ, Qdrant cho vector ngữ nghĩa). |
    | <color:#D32F2F><b>Nguyên tắc bất biến:</b></color> | <b>Strict Downward Layering</b> | <b>Không nhảy tầng trái phép, không chu trình phụ thuộc chéo (Acyclic), bảo toàn tính sửa đổi (Modifiability).</b> |
endlegend
@enduml
```

---

## 2. Nhiệm vụ 2: Thiết kế Sơ đồ Lớp Tĩnh (Static Class Diagram)

### 2.1. Phân tích thiết kế phân hệ xử lý bệnh án `RecordParser`

Mã gợi ý ban đầu từ đề bài chỉ gồm các thuộc tính và phương thức cơ bản. Để đáp ứng môi trường lâm sàng thực tế và đạt chuẩn thiết kế phần mềm hướng đối tượng (OOAD), mô hình lớp tĩnh được mở rộng hoàn chỉnh:

1. **`PatientRecord`**:
   - Quản lý toàn bộ thông tin vòng đời của tài liệu y tế được tải lên.
   - Lưu trữ cả văn bản thô (`rawText`) và văn bản đã qua xử lý khử định danh (`sanitizedText`).
   - Tích hợp kiểm tra mã băm SHA-256 (`checksumSha256`) để phát hiện giả mạo dữ liệu y tế, cùng trạng thái xử lý lâm sàng (`ProcessingStatus`).

2. **`RecordParser`**:
   - Đóng vai trò lớp điều phối xử lý chính (Facade / Controller cho phân hệ Parser).
   - Tích hợp thành phần `PIIRedactor` để bảo vệ dữ liệu PII ngay trước khi trích xuất.
   - Áp dụng mẫu thiết kế **Strategy Pattern** thông qua giao diện `INERExtractor`, cho phép thay thế hoặc nâng cấp engine AI (như từ BioBERT sang RoBERTa hoặc mô hình chuyên sâu khác) mà không phải viết lại logic bóc tách của parser.

3. **`INERExtractor` & `LocalBERTExtractor`**:
   - `INERExtractor` là interface trừu tượng định nghĩa hợp đồng trích xuất thực thể.
   - `LocalBERTExtractor` là lớp hiện thực (Realization) chạy mô hình BioBERT lượng tử hóa nội bộ trên GPU NVIDIA RTX 4090 (24GB VRAM) tuân thủ đúng ràng buộc phần cứng TC-01 và cấm gọi API bên ngoài TC-02.

4. **`MedicalEntity` & `MedicalEntities`**:
   - `MedicalEntity`: Biểu diễn từng thực thể y khoa cụ thể với vị trí offset ký tự trong văn bản gốc, mã chuẩn y tế quốc tế (`standardCode`: ICD-10 cho bệnh danh, ATC cho dược phẩm), điểm số tin cậy (`confidenceScore`), và cờ xác thực lâm sàng bởi bác sĩ (`isClinicallyVerified`).
   - `MedicalEntities`: Lớp tập hợp (Collection Class) đóng gói danh sách thực thể, cung cấp các hàm nghiệp vụ như tính độ tin cậy trung bình, lọc theo phân loại `EntityType`, và xuất khẩu định dạng chuẩn hóa JSON / HL7 FHIR.

### 2.2. Chi tiết thuộc tính, phương thức và bội số quan hệ (Multiplicities)

- **Phạm vi truy cập (Access Modifiers):**
  - Tất cả các trường dữ liệu nội tại đều được đóng gói nghiêm ngặt bằng phạm vi Private (`-`).
  - Các hàm tiện ích nghiệp vụ và phương thức truy cập được định nghĩa Public (`+`).
  - Sử dụng các Enum chuẩn hóa (`EntityType`, `ProcessingStatus`, `DocumentType`) để ngăn ngừa lỗi kiểu dữ liệu dạng chuỗi tự do (Stringly Typed anti-pattern).
- **Bội số quan hệ (Multiplicities):**
  - `RecordParser (1) ..> (0..*) PatientRecord`: Một đối tượng parser có thể xử lý nhiều tài liệu bệnh án theo thời gian (`uses`).
  - `RecordParser (1) ---> (1) MedicalEntities`: Mỗi phiên xử lý của parser kết xuất ra đúng 1 tập thực thể `MedicalEntities` (`creates`).
  - `RecordParser (1) o--- (1) PIIRedactor`: Parser tham chiếu module khử PII dùng chung (Shared Component) theo quan hệ Aggregation (o--).
  - `RecordParser (1) o--- (1) INERExtractor`: Parser tham chiếu giao diện engine NER theo quan hệ Aggregation (Strategy Pattern).
  - `LocalBERTExtractor (1) ..|> (1) INERExtractor`: Quan hệ hiện thực hóa (Realization).
  - `MedicalEntities (1) *--- (0..*) MedicalEntity`: Quan hệ Composition, tập thực thể chứa từ 0 đến nhiều đối tượng `MedicalEntity`.

### 2.3. Hình ảnh kết xuất Class Diagram

![Static Class Diagram](./diagrams/png/class_diagram.png)

Hình 2: Sơ đồ Lớp Tĩnh của Phân hệ Xử lý Bệnh án RecordParser (Static Class Diagram)

### 2.4. Mã nguồn PlantUML của Class Diagram (`class_diagram.puml`)

```plantuml
@startuml
skinparam classAttributeIconSize 0
skinparam shadowing false
skinparam roundCorner 8
skinparam defaultFontName "Segoe UI"
skinparam defaultFontSize 11
skinparam classFontSize 12
skinparam classFontStyle bold

' Palette màu sắc trực quan
skinparam class {
    BackgroundColor #FFFFFF
    BorderColor #263238
    ArrowColor #37474F
}
skinparam interface {
    BackgroundColor #E1F5FE
    BorderColor #0288D1
}
skinparam enum {
    BackgroundColor #FFF8E1
    BorderColor #FFA000
}

title Sơ đồ Lớp Tĩnh - Phân hệ Xử lý Bệnh án RecordParser (Static Class Diagram)\nHệ thống Bệnh án Thông minh (Intelligent Medical Record System - IMRS)

' ====================================================================
' ĐỊNH NGHĨA CÁC ENUM
' ====================================================================
enum EntityType <<enumeration>> {
    + DISEASE_NAME
    + MEDICATION
    + DOSAGE
    + SYMPTOM
    + CLINICAL_PROCEDURE
    + LAB_VALUE
}

enum ProcessingStatus <<enumeration>> {
    + UPLOADED
    + PRE_SANITIZED
    + PARSED_PENDING_REVIEW
    + CLINICALLY_VERIFIED
    + REJECTED
}

enum DocumentType <<enumeration>> {
    + PDF_SCAN
    + PRESCRIPTION_IMAGE
    + DISCHARGE_SUMMARY
    + LAB_REPORT
}

' ====================================================================
' ĐỊNH NGHĨA CÁC LỚP CHÍNH
' ====================================================================

class PatientRecord {
    - recordId: String
    - patientId: String
    - rawText: String
    - sanitizedText: String
    - fileType: DocumentType
    - fileSizeInBytes: long
    - uploadedAt: DateTime
    - status: ProcessingStatus
    - checksumSha256: String
    - isSanitized: boolean
    --
    + getRecordId(): String
    + getPatientId(): String
    + getRawText(): String
    + getSanitizedText(): String
    + setSanitizedText(text: String): void
    + updateStatus(newStatus: ProcessingStatus): void
    + isSanitized(): boolean
    + validateChecksum(): boolean
}

interface INERExtractor <<interface>> {
    + extractEntities(clinicalText: String): List<MedicalEntity>
    + getSupportedEntityTypes(): List<EntityType>
    + getEngineMetadata(): String
}

class LocalBERTExtractor {
    - modelWeightsPath: String
    - device: String = "cuda:0"
    - batchSize: int = 16
    - maxSequenceLength: int = 512
    - isQuantized: boolean = true
    --
    + extractEntities(clinicalText: String): List<MedicalEntity>
    + getSupportedEntityTypes(): List<EntityType>
    + getEngineMetadata(): String
    - tokenize(text: String): List<String>
    - runInference(tokens: List<String>): List<MedicalEntity>
}

class PIIRedactor {
    - regexRules: List<String>
    - dictionaryTrie: Map<String, String>
    - redactionMask: String = "[REDACTED_PII]"
    - isAuditLogged: boolean = true
    --
    + redactPII(inputText: String): String
    + scanSensitiveTokens(text: String): List<String>
    + verifySanitization(text: String): boolean
    - logRedactionAudit(recordId: String, matchCount: int): void
}

class RecordParser {
    - parserVersion: String = "2.1.0"
    - minConfidenceThreshold: float = 0.75
    - maxTokenLength: int = 4096
    - isStrictParsing: boolean = true
    - piiRedactor: PIIRedactor
    - nerExtractor: INERExtractor
    --
    + parseRecord(record: PatientRecord): MedicalEntities
    + preValidate(record: PatientRecord): boolean
    + segmentSections(rawText: String): Map<String, String>
    + filterLowConfidence(entities: MedicalEntities, threshold: float): MedicalEntities
    + setExtractionEngine(engine: INERExtractor): void
    + getParserMetrics(): Map<String, Object>
}

class MedicalEntity {
    - entityId: String
    - entityType: EntityType
    - rawMentionText: String
    - normalizedName: String
    - standardCode: String
    - startCharIndex: int
    - endCharIndex: int
    - confidenceScore: float
    - isClinicallyVerified: boolean
    --
    + getEntityId(): String
    + getEntityType(): EntityType
    + getRawMentionText(): String
    + getNormalizedName(): String
    + getStandardCode(): String
    + getConfidenceScore(): float
    + isHighConfidence(): boolean
    + markAsVerified(doctorId: String): void
    + toFormattedString(): String
}

class MedicalEntities {
    - collectionId: String
    - recordId: String
    - entitiesList: List<MedicalEntity>
    - confidenceScores: Map<String, float>
    - extractionTimestamp: DateTime
    - totalEntitiesCount: int
    --
    + addEntity(entity: MedicalEntity): void
    + getEntities(): List<MedicalEntity>
    + getEntitiesByType(type: EntityType): List<MedicalEntity>
    + getAverageConfidence(): float
    + exportToJSON(): String
    + exportToFHIR(): String
    + validateCompleteness(): boolean
}

' ====================================================================
' QUAN HỆ GIỮA CÁC LỚP VÀ BỘI SỐ QUAN HỆ (MULTIPLICITIES)
' ====================================================================

RecordParser "1" .right.> "0..*" PatientRecord : <<uses>> Nhận đầu vào để xử lý
RecordParser "1" -down-> "1" MedicalEntities : <<creates>> Kết xuất tập thực thể
RecordParser "1" o-- "1" PIIRedactor : <<aggregation>> Tích hợp module che PII (dùng chung)
RecordParser "1" o-- "1" INERExtractor : <<aggregation>> Ủy quyền bóc tách NER (Strategy)
LocalBERTExtractor .up.|> INERExtractor : <<realization>> Cài đặt trích xuất BioBERT

MedicalEntities "1" *-- "0..*" MedicalEntity : <<composition>> Chứa danh sách thực thể
MedicalEntity "0..*" ..> EntityType : <<typed>> Phân loại kiểu thực thể
PatientRecord "0..*" ..> ProcessingStatus : <<state>> Trạng thái vòng đời
PatientRecord "0..*" ..> DocumentType : <<format>> Định dạng tệp y tế

' ====================================================================
' BẢN CHÚ GIẢI (LEGEND) CHI TIẾT
' ====================================================================
legend bottom right
    |= Ký hiệu |= Loại quan hệ |= Ý nghĩa & Ví dụ trong Mô hình |
    | <color:#37474F><b>Dashed with Arrow (..>)</b></color> | <b>Dependency (Phụ thuộc)</b> | Một lớp sử dụng lớp hoặc Enum khác làm kiểu dữ liệu/tham số. Ví dụ: MedicalEntity ..> EntityType. |
    | <color:#37474F><b>Solid with Arrow (-->)</b></color> | <b>Creation / Navigation</b> | Lớp này khởi tạo và điều hướng đối tượng lớp khác. Ví dụ: RecordParser <<creates>> MedicalEntities. |
    | <color:#0288D1><b>Dashed with Triangle (..<U+007C>>)</b></color> | <b>Realization (Hiện thực)</b> | Lớp cụ thể cài đặt một Interface hợp đồng. Ví dụ: LocalBERTExtractor ..<U+007C>> INERExtractor. |
    | <color:#263238><b>Solid with Filled Diamond (*--)</b></color> | <b>Composition (Hợp thành)</b> | Quan hệ sở hữu vòng đời chặt chẽ (phần tử con không tồn tại độc lập). Ví dụ: MedicalEntities *-- MedicalEntity. |
    | <color:#263238><b>Solid with Hollow Diamond (o--)</b></color> | <b>Aggregation (Tổng hợp)</b> | Quan hệ "has-a" lỏng lẻo, phần tử con có thể tồn tại độc lập / dùng chung. Ví dụ: RecordParser o-- PIIRedactor. |
    | <b>"1", "0..*", "1..*"</b> | <b>Multiplicities (Bội số)</b> | Chỉ số số lượng đối tượng tham gia liên kết ở hai đầu mối quan hệ. |
endlegend
@enduml
```

---

## 3. Nhiệm vụ 3: Thiết kế Mô hình Thực thể Dữ liệu Tĩnh (Data Model)

### 3.1. Đặc tả các thực thể nghiệp vụ và ràng buộc PII

Mô hình dữ liệu tĩnh được thiết kế dựa trên tiêu chuẩn cơ sở dữ liệu quan hệ PostgreSQL 16, đảm bảo tính toàn vẹn tham chiếu (Referential Integrity) và tuân thủ các ràng buộc ASR-SEC-01 (Bảo vệ an toàn PII) và TC-02:

1. **`Patient` (Bảng Bệnh nhân):**
   - Khóa chính: `id UUID <<PK>>`.
   - `mrn VARCHAR(32) <<UNIQUE>>`: Mã định danh y tế duy nhất (Medical Record Number) phục vụ tích hợp với hệ thống HIS bệnh viện.
   - Các trường PII nhạy cảm: `full_name_masked` (tên đã mã hóa/che giấu), `birth_year` (lưu năm sinh thay vì ngày sinh chính xác để giảm rủi ro định danh gián tiếp), `phone_hash` (mã băm mật mã HMAC-SHA256 của số điện thoại nhằm phục vụ đối soát định danh mà không lưu số điện thoại thực tế).

2. **`MedicalRecord` (Bảng Hồ sơ Bệnh án):**
   - Khóa chính: `id UUID <<PK>>`.
   - Khóa ngoại: `patient_id UUID <<FK>>` liên kết tới bảng `Patient`, `doctor_id UUID <<FK>>` liên kết tới bác sĩ phụ trách.
   - Quản lý tệp và nội dung: `raw_file_uri` (đường dẫn lưu trữ tệp mã hóa trên hệ thống tệp nội bộ), `file_hash_sha256` (kiểm tra tính toàn vẹn), `encrypted_raw_text` (BYTEA mã hóa AES-256 GCM), và `sanitized_text` (TEXT đã khử định danh PII). Các cột `encrypted_raw_text`, `sanitized_text`, `file_hash_sha256`, `record_type`, `visit_date` đều ở chế độ Nullable trong giai đoạn tiếp nhận ban đầu (PENDING) để tránh vi phạm ràng buộc NOT NULL khi Gateway ghi nhận tệp âm thanh.

3. **`AILog` (Bảng Nhật ký Truy vấn AI & Kiểm toán An ninh):**
   - Khóa chính: `id UUID <<PK>>`.
   - Khóa ngoại: `doctor_id UUID <<FK>>` (bắt buộc), `patient_id UUID <<FK, Nullable>>`, và `medical_record_id UUID <<FK, Nullable>>`. Việc cho phép `patient_id` và `medical_record_id` có giá trị Nullable cho phép hệ thống ghi nhật ký cả những câu hỏi tra cứu phác đồ chung (không gắn với hồ sơ cụ thể) lẫn các truy vấn tóm tắt hồ sơ chuyên biệt.
   - Đo lường chất lượng dịch vụ:
     - `ttft_ms`: Thời gian bắt đầu phản hồi (Time-to-First-Token) để kiểm chứng kịch bản **ASR-PERF-01** (yêu cầu $\le 1.5\text{s}$).
     - `total_latency_ms`: Tổng thời gian xử lý truy vấn AI.
     - `prompt_tokens` & `completion_tokens`: Giám sát tài nguyên suy luận.
     - `is_fallback`: Cờ đánh dấu truy vấn được phục vụ bởi mô hình CPU dự phòng khi LLM GPU chính bị ngắt kết nối (kiểm chứng kịch bản **ASR-AVAIL-01**).
     - `security_alert_flag`: Cờ cảnh báo khi phát hiện các mẫu tấn công SQL Injection hoặc Prompt Injection (kiểm chứng kịch bản **ASR-SEC-01**).
     - `retrieved_chunk_ids JSONB`: Danh sách các mã chunk vector phác đồ y khoa đã được trích xuất từ Qdrant để làm căn cứ nguồn (trích dẫn y khoa).

4. **Các thực thể mở rộng đi kèm (`MedicalEntity`, `Doctor`):**
   - `MedicalEntity`: Lưu trữ từng thực thể lâm sàng bóc tách được (bệnh danh, thuốc, liều lượng, mã ICD-10) gắn với từng bệnh án.
   - `Doctor`: Quản lý thông tin tài khoản bác sĩ, khoa lâm sàng và phân quyền vai trò.

### 3.2. Mối liên kết khóa chính (PK), khóa ngoại (FK) và bội số quan hệ

| Thực thể nguồn | Bội số | Thực thể đích | Bội số | Loại quan hệ | Ràng buộc Khóa ngoại (FK Constraint) |
| :--- | :---: | :--- | :---: | :--- | :--- |
| **Patient** | 1 | **MedicalRecord** | 0..* | One-to-Many | `MedicalRecord.patient_id -> Patient.id (ON DELETE RESTRICT)` |
| **Doctor** | 1 | **MedicalRecord** | 0..* | One-to-Many | `MedicalRecord.doctor_id -> Doctor.id (ON DELETE RESTRICT)` |
| **MedicalRecord** | 1 | **MedicalEntity** | 0..* | One-to-Many | `MedicalEntity.medical_record_id -> MedicalRecord.id (ON DELETE CASCADE)` |
| **Doctor** | 1 | **AILog** | 0..* | One-to-Many | `AILog.doctor_id -> Doctor.id (ON DELETE RESTRICT)` |
| **Patient** | 1 | **AILog** | 0..* | One-to-Many (Optional) | `AILog.patient_id -> Patient.id (ON DELETE SET NULL)` |
| **MedicalRecord** | 1 | **AILog** | 0..* | One-to-Many (Optional) | `AILog.medical_record_id -> MedicalRecord.id (ON DELETE SET NULL)` |

### 3.3. Hình ảnh kết xuất Data Model (ERD)

![Data Model ERD](./diagrams/png/data_model.png)

Hình 3: Sơ đồ Quan hệ Thực thể Dữ liệu Tĩnh (Data Model - Entity Relationship Diagram)

### 3.4. Mã nguồn PlantUML của Data Model (`data_model.puml`)

```plantuml
@startuml
skinparam linetype ortho
skinparam roundCorner 8
skinparam shadowing false
skinparam defaultFontName "Segoe UI"
skinparam defaultFontSize 11
skinparam titleFontSize 13
skinparam titleFontStyle bold

' Tùy biến bảng thực thể
skinparam entity {
    BackgroundColor #FFFFFF
    BorderColor #263238
    HeaderBackgroundColor #ECEFF1
}

title Sơ đồ Quan hệ Thực thể Dữ liệu Tĩnh (Data Model - Entity Relationship Diagram)\nHệ thống Bệnh án Thông minh (Intelligent Medical Record System - IMRS)

' ====================================================================
' ĐỊNH NGHĨA CÁC THỰC THỂ DỮ LIỆU
' ====================================================================

entity "Patient\n(Bệnh nhân)" as Patient {
    * id : UUID <<PK>>
    --
    * mrn : VARCHAR(32) <<UNIQUE>>
    * full_name_masked : VARCHAR(128)
    * birth_year : INTEGER
    * gender : VARCHAR(16)
    blood_group : VARCHAR(8)
    * phone_hash : VARCHAR(64)
    address_city : VARCHAR(64)
    * created_at : TIMESTAMPTZ
    * updated_at : TIMESTAMPTZ
}

entity "Doctor\n(Bác sĩ / Cán bộ y tế)" as Doctor {
    * id : UUID <<PK>>
    --
    * employee_code : VARCHAR(32) <<UNIQUE>>
    * full_name : VARCHAR(128)
    * department : VARCHAR(64)
    * role_name : VARCHAR(32)
    * is_active : BOOLEAN
    * created_at : TIMESTAMPTZ
}

entity "MedicalRecord\n(Hồ sơ bệnh án)" as MedicalRecord {
    * id : UUID <<PK>>
    --
    * patient_id : UUID <<FK>>
    * doctor_id : UUID <<FK>>
    record_type : VARCHAR(32) <<Nullable giai đoạn PENDING>>
    * raw_file_uri : VARCHAR(512)
    file_hash_sha256 : VARCHAR(64) <<Nullable giai đoạn PENDING>>
    encrypted_raw_text : BYTEA <<AES-256 GCM, Nullable giai đoạn PENDING>>
    sanitized_text : TEXT <<PII-Redacted, Nullable giai đoạn PENDING>>
    * parse_status : VARCHAR(32) <<PENDING, PROCESSING, COMPLETED, FAILED>>
    retry_count : INTEGER <<Default 0>>
    error_code : VARCHAR(64) <<Nullable>>
    visit_date : DATE <<Nullable giai đoạn PENDING>>
    * uploaded_at : TIMESTAMPTZ
    verified_at : TIMESTAMPTZ
}

entity "MedicalEntity\n(Thực thể y khoa NER)" as MedicalEntity {
    * id : UUID <<PK>>
    --
    * medical_record_id : UUID <<FK>>
    * entity_type : VARCHAR(32)
    * raw_mention_text : VARCHAR(256)
    * normalized_name : VARCHAR(256)
    standard_code : VARCHAR(64)
    * confidence_score : NUMERIC(5,4)
    * is_verified : BOOLEAN
    * created_at : TIMESTAMPTZ
}

entity "AILog\n(Nhật ký truy vấn AI & Audit)" as AILog {
    * id : UUID <<PK>>
    --
    * doctor_id : UUID <<FK>>
    patient_id : UUID <<FK, Nullable>>
    medical_record_id : UUID <<FK, Nullable>>
    * query_type : VARCHAR(32)
    * sanitized_query : TEXT
    ai_response_text : TEXT <<Nullable - Trống khi bị chặn tại Gateway>>
    retrieved_chunk_ids : JSONB <<Nullable>>
    served_by_model : VARCHAR(64) <<Nullable>>
    prompt_tokens : INTEGER <<Nullable>>
    completion_tokens : INTEGER <<Nullable>>
    ttft_ms : INTEGER <<Nullable>>
    * total_latency_ms : INTEGER
    * is_fallback : BOOLEAN
    * security_alert_flag : BOOLEAN
    * created_at : TIMESTAMPTZ
}

' ====================================================================
' CÁC MỐI QUAN HỆ VÀ BỘI SỐ (MULTIPLICITIES - CROW'S FOOT NOTATION)
' ====================================================================

' 1 Bệnh nhân có từ 0 đến nhiều bệnh án (1 đến 0..*)
Patient ||--o{ MedicalRecord : "1 .. 0..*\n(sở hữu hồ sơ)"

' 1 Bác sĩ phụ trách / lập 0 đến nhiều bệnh án (1 đến 0..*)
Doctor ||--o{ MedicalRecord : "1 .. 0..*\n(lập bệnh án)"

' 1 Bệnh án bóc tách được 0 đến nhiều thực thể y khoa (1 đến 0..*)
MedicalRecord ||--o{ MedicalEntity : "1 .. 0..*\n(trích xuất NER)"

' 1 Bác sĩ thực hiện 0 đến nhiều lượt truy vấn AI (1 đến 0..*)
Doctor ||--o{ AILog : "1 .. 0..*\n(thực hiện truy vấn)"

' 1 Bệnh nhân có thể được gắn kết với 0 đến nhiều lượt truy vấn AI (1 đến 0..*)
Patient ||--o{ AILog : "1 .. 0..*\n(được tra cứu)"

' 1 Bệnh án có thể được đối soát trong 0 đến nhiều nhật ký AI (1 đến 0..*)
MedicalRecord ||--o{ AILog : "1 .. 0..*\n(được tham chiếu)"

' ====================================================================
' BẢN CHÚ GIẢI (LEGEND) CẤU TRÚC DỮ LIỆU & QUAN HỆ THỰC THỂ
' ====================================================================
legend bottom right
    |= Ký hiệu |= Ý nghĩa trong Sơ đồ Thực thể Dữ liệu (ERD) |= Minh họa trong Hệ thống IMRS |
    | <b><<PK>></b> | <b>Primary Key (Khóa chính)</b> | Khóa định danh duy nhất của bản ghi (UUID v4 ngẫu nhiên). |
    | <b><<FK>></b> | <b>Foreign Key (Khóa ngoại)</b> | Khóa tham chiếu bảo toàn tính toàn vẹn dữ liệu (Referential Integrity). |
    | <b>* (Dấu sao)</b> | <b>Mandatory Column (Bắt buộc)</b> | Cột NOT NULL, bắt buộc có giá trị khi khởi tạo (các cột Nullable phục vụ ghi log khi bị Gateway chặn). |
    | <b><U+007C><U+007C>--o{</b> | <b>One-to-Zero-or-Many (1 đến 0..*)</b> | 1 Patient có 0 hoặc nhiều MedicalRecord; 1 Doctor có 0 hoặc nhiều AILog. |
    | <b>JSONB / TEXT</b> | <b>Semi-structured Data Types</b> | Lưu trữ danh sách chunk vector từ Qdrant và nội dung đã che PII. |
endlegend
@enduml
```

---

## 4. Bản Chú Giải Quy Ước Đường Nối (Architectural Legend)

Bản chú giải dưới đây định nghĩa chi tiết bản chất kỹ thuật, ý nghĩa toán học/ngữ nghĩa UML và các trường hợp áp dụng cụ thể trong hệ thống IMRS cho từng loại đường nối được sử dụng trong các sơ đồ:

| Loại đường nối | Cú pháp PlantUML | Ký hiệu hình học | Bản chất ngữ nghĩa UML | Ứng dụng cụ thể trong IMRS |
| :--- | :---: | :---: | :--- | :--- |
| **Association (Liên kết)** | `A -- B` hoặc `A --> B` | Đường liền nét có hoặc không có mũi tên định hướng | Thể hiện mối liên kết ngữ nghĩa giữa hai lớp hoặc thực thể. Một lớp nắm giữ tham chiếu lâu dài tới đối tượng lớp kia. | `RecordParser --> MedicalEntities` (đối tượng parser điều hướng và quản lý tập kết quả thực thể). |
| **Dependency (Phụ thuộc)** | `A ..> B` | Đường nét đứt có mũi tên đơn | Thể hiện quan hệ phụ thuộc tạm thời ("uses" / "calls"). Thay đổi trong định nghĩa của B có thể khiến A phải thay đổi, nhưng A không trực tiếp sở hữu vòng đời của B. | `RecordParser ..> PatientRecord` (parser nhận `PatientRecord` làm tham số đầu vào trong lời gọi phương thức `parseRecord`). |
| **Realization (Hiện thực hóa)** | `A ..\|> B` | Đường nét đứt với đầu mũi tên tam giác rỗng | Thể hiện một lớp cụ thể cài đặt (implement) toàn bộ hợp đồng giao diện do một Interface trừu tượng quy định. | `LocalBERTExtractor ..\|> INERExtractor` (lớp giải thuật BioBERT hiện thực hóa interface bóc tách NER). |
| **Composition (Hợp thành)** | `A *-- B` | Đường liền nét với hình thoi đặc ở đầu lớp chủ quản | Quan hệ sở hữu toàn thể - bộ phận có tính chất ràng buộc vòng đời tuyệt đối. Nếu đối tượng toàn thể bị hủy, đối tượng thành phần bị hủy theo. | `MedicalEntities *-- MedicalEntity` (danh sách thực thể thuộc về một phiên kết quả; nếu phiên kết quả bị xóa, các thực thể mất ý nghĩa độc lập). |
| **Aggregation (Tổng hợp)** | `A o-- B` | Đường liền nét với hình thoi rỗng ở đầu lớp chủ quản | Quan hệ sở hữu toàn thể - bộ phận dạng lỏng lẻo ("has-a"). Đối tượng thành phần có thể tồn tại độc lập với đối tượng chứa nó. | `RecordParser o-- INERExtractor` (parser gắn kết với một engine NER; engine có thể được thay thế hoặc chia sẻ). |
| **Downward Layering (Phân lớp một chiều)** | `LayerA -down-> LayerB` | Đường liền nét hướng xuống dưới | Quy ước giao tiếp một chiều nghiêm ngặt trong kiến trúc phân lớp. Tầng trên chỉ được phép gọi các API công khai của tầng dưới liền kề. | `WebUIController -down-> RecordParser`, `Persistence Layer -down-> Database Layer`. Cấm tuyệt đối chiều ngược lại. |
| **Crow's Foot Relationship (Quan hệ CSDL)** | `\|\|--o{` | Thanh đôi một đầu, ba chạc hình chân quạ có vòng tròn ở đầu kia | Biểu diễn quan hệ One-to-Zero-or-Many (1 đến 0..*) trong mô hình dữ liệu quan hệ (ERD). Phía thanh đôi là thực thể cha (bắt buộc duy nhất), phía chân quạ là thực thể con (có thể không có hoặc có nhiều). | `Patient \|\|--o{ MedicalRecord`: Một bệnh nhân có thể chưa có hoặc có nhiều bệnh án, nhưng mỗi bệnh án bắt buộc thuộc về đúng một bệnh nhân. |

---

## 5. Thuyết Minh Giải Trình Kiến Trúc Tĩnh (Modifiability Rationale)

Việc thiết kế cấu trúc tĩnh phân lớp (Layered View) và cấu trúc module hóa (Decomposition View) cho hệ thống **Intelligent Medical Record System (IMRS)** đóng vai trò quyết định trong việc thỏa mãn thuộc tính chất lượng **Khả năng Bảo trì và Tiến hóa (Modifiability)** theo tiêu chuẩn đánh giá của Viện Kỹ nghệ Phần mềm CMU SEI. Dưới đây là 4 luận điểm giải trình kiến trúc chuyên sâu:

### Đoạn 1: Phân tách mối quan tâm và cô lập tác động thay đổi qua kiến trúc Strict Layering

Hệ thống áp dụng chiến thuật phân rã mô-đun (*Split Module*) và phân lớp đóng nghiêm ngặt (*Strict Closed Layering*), tạo ra ranh giới trừu tượng rõ rệt giữa Presentation Layer, Business Logic Layer, Persistence Layer và Database Layer. Nhờ nguyên tắc phụ thuộc một chiều (`-down->`), các quyết định thay đổi công nghệ ở tầng trên cùng (chẳng hạn như việc nâng cấp giao diện WebUI từ React sang Next.js, hoặc bổ sung giao diện giọng nói `SpeechInterface` cho bác sĩ di động) hoàn toàn không lan truyền hay gây ra bất kỳ tác động hồi quy nào tới logic bóc tách lâm sàng của `RecordParser` hay các thuật toán tra cứu RAG của `QueryOrchestrator`. Ngược lại, tầng Presentation không trực tiếp truy cập vào cơ sở dữ liệu, loại bỏ hoàn toàn nguy cơ rò rỉ các câu lệnh SQL hoặc lộ cấu trúc bảng ra ngoài giao diện người dùng. Sự cô lập này giúp giảm chi phí kiểm thử hồi quy (*Regression Testing Cost*) từ mức toàn hệ thống xuống mức từng module riêng biệt khi hệ thống phát triển tính năng mới.

### Đoạn 2: Trừu tượng hóa lưu trữ qua Persistence Layer và chiến thuật Use an Intermediary

Persistence Layer đóng vai trò một phần tử trung gian (*Use an Intermediary*) để trừu tượng hóa toàn bộ cơ chế lưu trữ phía dưới thông qua `RelationalDBConnector` và `VectorDBConnector`. Trong bối cảnh ràng buộc kỹ thuật TC-03 và ngân sách dự án hạn hẹp BC-01 (\$15,000), hệ thống hiện sử dụng Qdrant làm kho lưu trữ vector độc lập. Tuy nhiên, nếu trong tương lai bệnh viện quyết định hợp nhất toàn bộ hạ tầng vào PostgreSQL bằng cách kích hoạt extension `pgvector` nhằm tiết kiệm tài nguyên quản trị và chi phí vận hành máy chủ, đội ngũ kỹ sư chỉ cần điều chỉnh mã nguồn nội bộ bên trong `VectorDBConnector` (chuyển đổi endpoint từ gRPC Qdrant sang SQL query pgvector) mà **không phải sửa đổi bất kỳ một dòng mã nào** trong `QueryOrchestrator` ở tầng Business Logic. Tương tự, nếu cơ sở dữ liệu quan hệ cần chuyển từ PostgreSQL cục bộ sang cơ sở dữ liệu phân tán (như CockroachDB), chỉ có `RelationalDBConnector` cần thay đổi driver kết nối.

### Đoạn 3: Ứng dụng Strategy Pattern và trì hoãn ràng buộc để dễ dàng nâng cấp mô hình AI

Tại tầng nghiệp vụ, module `RecordParser` được thiết kế theo nguyên lý Đảo ngược phụ thuộc (Dependency Inversion Principle) và mẫu thiết kế Chiến lược (*Strategy Pattern*). Thay vì gắn cứng mã nguồn vào một thư viện NER cụ thể, `RecordParser` giao tiếp với engine bóc tách thông qua interface trừu tượng `INERExtractor`. Lớp `LocalBERTExtractor` chỉ là một hiện thực cụ thể (`realization`) thực thi mô hình BioBERT trên GPU 4090. Khi các mô hình ngôn ngữ y khoa tiên tiến hơn ra đời (ví dụ: các mô hình chuyên biệt tiếng Việt như ViHealthBERT hoặc các mô hình lượng tử hóa 4-bit mới), lập trình viên chỉ cần tạo thêm một lớp hiện thực mới (ví dụ: `VietnameseClinicalExtractor ..|> INERExtractor`) và cấu hình đưa vào `RecordParser` qua phương thức `setExtractionEngine()`. Chiến thuật trì hoãn ràng buộc (*Defer Binding*) này cho phép hệ thống liên tục nâng cấp độ chính xác nhận diện thực thể mà không phá vỡ cấu trúc của đối tượng kết quả `MedicalEntities`, đảm bảo tuổi thọ kiến trúc lâu dài cho dự án.

### Đoạn 4: Bảo vệ an toàn dữ liệu PII và kiểm toán truy vết gắn liền với kiến trúc dữ liệu

Kiến trúc tĩnh giải quyết trọn vẹn sự đánh đổi giữa tính tiện ích của AI và ràng buộc an toàn dữ liệu y tế quốc gia (TC-02, ASR-SEC-01). Bằng việc đặt module `PIIRedactor` như một bộ lọc bắt buộc trong tầng Business Logic, mọi văn bản bệnh án đều phải đi qua bước khử định danh trước khi lưu trữ hoặc chuyển sang module AI. Đồng thời, trong mô hình dữ liệu tĩnh, bảng `Patient` được thiết kế chỉ lưu trữ dữ liệu đã che giấu (`full_name_masked`, `phone_hash`), trong khi bảng `AILog` được thiết kế độc lập với các trường chỉ số hiệu năng cụ thể (`ttft_ms`, `is_fallback`, `security_alert_flag`). Thiết kế này vừa bảo toàn tính toàn vẹn dữ liệu cho hoạt động khám chữa bệnh, vừa cung cấp khả năng quan sát (Observability) và kiểm toán (Auditability) minh bạch. Khi các cơ quan quản lý y tế ban hành quy định bảo mật mới, quản trị viên chỉ cần cập nhật danh mục quy tắc regex và từ điển trie bên trong `PIIRedactor` mà không phải tái cấu trúc lại toàn bộ lược đồ cơ sở dữ liệu của bệnh viện.

---

## 6. Tổng Kết Danh Mục Sản Phẩm Trong Thư Mục `LAB2/`

| STT | Tên tập tin | Định dạng | Trách nhiệm & Mô tả nội dung |
| :---: | :--- | :---: | :--- |
| 1 | `LAB2/LAB2_DIAGRAMS.md` | Markdown | **Tài liệu nộp bài chính thức** của Lab 2 chứa đầy đủ mã nguồn PlantUML, hình ảnh kết xuất, bản chú giải Legend và 4 đoạn văn giải trình Modifiability chuyên sâu. |
| 2 | `LAB2/diagrams/puml/layered_view.puml` | PlantUML | Mã nguồn sơ đồ phân lớp hệ thống thể hiện 4 tầng (Presentation, Business Logic, Persistence, Database) và các đường giao tiếp một chiều `-down->`. |
| 3 | `LAB2/diagrams/png/layered_view.png` | PNG (Raster) | Hình ảnh kết xuất chất lượng cao của Sơ đồ Phân lớp Hệ thống (Layered View). |
| 4 | `LAB2/diagrams/puml/class_diagram.puml` | PlantUML | Mã nguồn Sơ đồ Lớp Tĩnh của phân hệ `RecordParser` với đầy đủ thuộc tính, phương thức, phạm vi truy cập và bội số quan hệ. |
| 5 | `LAB2/diagrams/png/class_diagram.png` | PNG (Raster) | Hình ảnh kết xuất chất lượng cao của Class Diagram module `RecordParser`. |
| 6 | `LAB2/diagrams/puml/data_model.puml` | PlantUML | Mã nguồn Sơ đồ Quan hệ Thực thể Dữ liệu (ERD) thể hiện liên kết giữa `Patient`, `MedicalRecord`, `AILog`, `MedicalEntity`, `Doctor`. |
| 7 | `LAB2/diagrams/png/data_model.png` | PNG (Raster) | Hình ảnh kết xuất chất lượng cao của Sơ đồ Thực thể Dữ liệu (Data Model). |
| 8 | `LAB.asproj` (Thư mục gốc) | XML/XMI | **Dự án ArchitectureStudio DÙNG CHUNG** quản lý toàn bộ Architectural Drivers Specification và liên kết trực tiếp tới khung nhìn phân lớp tĩnh. |
| 9 | `views/Layered View.asview` (Thư mục gốc) | XML/XMI | Khung nhìn phân lớp hệ thống chuẩn ArchitectureStudio GMF/EMF trong thư mục dùng chung `views/`. |

---
*Tài liệu hoàn thành ngày 24/10/2026 — Phục vụ môn học CMU-SE 403, Đại học Duy Tân.*
