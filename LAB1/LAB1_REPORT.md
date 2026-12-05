# Báo cáo Lab 1: Đặc tả Yêu cầu Kiến trúc và Kịch bản ASR

- **Môn học:** CMU-SE 403 - Kiến trúc và Thiết kế Phần mềm (Tích hợp AI/ML)
- **Hệ thống:** Intelligent Medical Record System (IMRS) - Hệ thống Bệnh án Thông minh
- **Tập tin báo cáo:** LAB1_REPORT.md
- **Tập tin xuất bản:** L1_NGUYENVANCHINH_29211165254.pdf

---

## 1. Xác định các Thực thể Hệ thống (Entities)

Toàn bộ các thực thể kiến trúc được quản lý tập trung trong tệp dự án dùng chung duy nhất [`LAB.asproj`](../LAB.asproj). Trong khuôn khổ Lab 1, hệ thống định vị 8 thực thể cốt lõi (`UCE01` $\rightarrow$ `UCE08`). *(Lưu ý: Tại Lab 3, để mô hình hóa tiến trình giải mã âm thanh bất đồng bộ, dự án được mở rộng thêm 3 thực thể `UCE09` AudioRecording, `UCE10` TranscriptionTask, và `UCE11` DeadLetterMessage, nâng tổng số lên 11 thực thể toàn vẹn).*

| ID | Entity | Mô tả | Provide assumptions | Requires assumptions |
| :--- | :--- | :--- | :--- | :--- |
| UCE01 | **Patient** | Bệnh nhân được theo dõi và điều trị tại bệnh viện. | Cung cấp thông tin nhân khẩu học và triệu chứng lâm sàng | Dữ liệu được bảo vệ nghiêm ngặt theo luật an toàn PII |
| UCE02 | **Doctor** | Bác sĩ hoặc nhân viên y tế có quyền tra cứu phác đồ và xử lý hồ sơ | Cung cấp yêu cầu chẩn đoán và xác nhận phác đồ điều trị | Hệ thống phản hồi nhanh với độ trễ thấp |
| UCE03 | **MedicalRecord** | Hồ sơ bệnh án chi tiết qua từng đợt khám của bệnh nhân | Lưu trữ lịch sử điều trị và kết quả xét nghiệm | Bảo toàn tính toàn vẹn và phân quyền truy cập chặt chẽ |
| UCE04 | **UnstructuredDocument** | Tệp y tế phi cấu trúc tải lên (ảnh đơn thuốc, bản quét PDF) | Nguồn dữ liệu thô phục vụ bóc tách OCR và NER | Hệ thống xử lý bất đồng bộ không làm nghẽn luồng chính |
| UCE05 | **MedicalEntity** | Thực thể y khoa bóc tách qua NER (bệnh danh, tên thuốc, liều dùng) | Dữ liệu có cấu trúc phục vụ đối soát lâm sàng | Độ chính xác cao và được bác sĩ duyệt lại |
| UCE06 | **ClinicalGuideline** | Phác đồ điều trị và hướng dẫn lâm sàng chuẩn của bệnh viện | Cơ sở tri thức chuẩn mực cho thuật toán RAG | Được cập nhật thường xuyên từ nguồn y khoa tin cậy |
| UCE07 | **KnowledgeEmbedding** | Vector nhúng đặc trưng của phác đồ phục vụ tìm kiếm tương đồng | Không gian vector ngữ nghĩa cho truy vấn Cosine similarity | Mô hình embedding chạy cục bộ trên GPU |
| UCE08 | **SecurityAuditLog** | Nhật ký an ninh theo dõi truy vấn và phát hiện bất thường | Lưu vết kiểm toán đầy đủ các hành vi truy cập và tấn công | Không thể bị xóa sửa bởi người dùng thông thường |

---

## 2. Xác định Ca sử dụng Chính (Use Cases)

Các ca sử dụng bám sát tệp dự án dùng chung [`LAB.asproj`](../LAB.asproj). Trong Lab 1, hệ thống thiết lập 5 ca sử dụng nền tảng (`UC01` $\rightarrow$ `UC05`). *(Lưu ý phân định rõ: `UC03: Tra cứu phác đồ điều trị bằng AI (RAG)` ánh xạ trực tiếp đến kịch bản hiệu năng truy vấn `ASR-PERF-01`. Tại Lab 3, hệ thống bổ sung `UC06: Xử lý bất đồng bộ lời dặn ghi âm lâm sàng Whisper STT` nhằm giải quyết bài toán nhập liệu âm thanh với **STT Ingestion SLA** riêng biệt $T_{ack} < 120$ ms, không gán lẫn vào ASR-PERF-01 của luồng RAG)*.

### UC01 — Tải lên và số hóa bệnh án phi cấu trúc

- **Mô tả:** Bác sĩ tải tệp PDF hoặc ảnh đơn thuốc lên hệ thống để số hóa.
- **Tiền điều kiện:** Bác sĩ đã đăng nhập hệ thống; tệp có định dạng hợp lệ (PDF, PNG, JPG).
- **Luồng chính:** Bác sĩ chọn tệp và nhấn tải lên; hệ thống kiểm tra hợp lệ và lưu vào kho tệp nội bộ; đẩy thông điệp vào hàng đợi để xử lý bất đồng bộ.
- **Hậu điều kiện:** Tệp được lưu trữ an toàn, bản ghi tài liệu ở trạng thái chờ OCR.
- **Luồng thay thế:** Nếu tệp sai định dạng hoặc quá dung lượng, hệ thống báo lỗi ngay cho bác sĩ.

### UC02 — Tự động trích xuất thực thể y khoa (NER)

- **Mô tả:** Worker chạy ngầm bóc tách bệnh danh, tên thuốc, liều dùng từ bệnh án.
- **Tiền điều kiện:** Tệp bệnh án đã được số hóa và OCR thành công.
- **Luồng chính:** Worker nhận tác vụ từ hàng đợi; chạy mô hình NER nội bộ; chuẩn hóa thực thể và tính điểm tin cậy; lưu thực thể vào CSDL.
- **Hậu điều kiện:** Các thực thể y khoa được lưu vào bảng MedicalEntity chờ bác sĩ đối soát.
- **Luồng thay thế:** Nếu điểm tin cậy thấp, đánh dấu cảnh báo cần bác sĩ duyệt thủ công.

### UC03 — Tra cứu phác đồ điều trị bằng AI (RAG)

- **Mô tả:** Bác sĩ hỏi đáp ngôn ngữ tự nhiên để tìm kiếm phác đồ điều trị phù hợp.
- **Tiền điều kiện:** Bác sĩ có phiên đăng nhập hợp lệ với vai trò Bác sĩ lâm sàng.
- **Luồng chính:** Bác sĩ nhập câu hỏi vào khung chat; hệ thống vector hóa câu hỏi; tìm kiếm đoạn phác đồ liên quan có lọc theo quyền; LLM nội bộ sinh câu trả lời kèm trích dẫn nguồn; stream kết quả về màn hình.
- **Hậu điều kiện:** Bác sĩ nhận được câu trả lời chính xác kèm căn cứ tài liệu.
- **Luồng thay thế:** Nếu không tìm thấy phác đồ phù hợp, thông báo và đề xuất câu hỏi thay thế.

### UC04 — Phân quyền và kiểm soát truy cập hồ sơ

- **Mô tả:** Kiểm soát quyền truy cập dữ liệu bệnh án theo vai trò người dùng.
- **Tiền điều kiện:** Người dùng gửi yêu cầu kèm token xác thực.
- **Luồng chính:** Hệ thống xác thực danh tính; đối chiếu ma trận phân quyền theo vai trò; lọc bỏ các trường thông tin nhạy cảm ngoài thẩm quyền.
- **Hậu điều kiện:** Người dùng chỉ xem được đúng phần dữ liệu được phép.
- **Luồng thay thế:** Nếu phát hiện hành vi truy cập trái phép, từ chối và ghi log an ninh.

### UC05 — Giám sát an ninh và ghi log kiểm toán

- **Mô tả:** Ghi nhận và giám sát toàn bộ hoạt động truy cập dữ liệu y tế PII.
- **Tiền điều kiện:** Hệ thống đang trong trạng thái vận hành.
- **Luồng chính:** Bắt giữ mọi yêu cầu từ người dùng tại API Gateway; kiểm tra dấu hiệu SQLi hoặc Prompt Injection; ghi vết đầy đủ vào SecurityAuditLog.
- **Hậu điều kiện:** 100% truy vấn và sự kiện an ninh được lưu vết toàn vẹn.
- **Luồng thay thế:** Nếu phát hiện mẫu tấn công nguy hiểm, kích hoạt chặn ngay lập tức và cảnh báo quản trị viên.

---

## 3. Thuộc tính Chất lượng và Kịch bản ASR (QAs & ASR Scenarios)

Các trường dưới đây phản ánh thông tin đã lưu trong `LAB.asproj`; Source, Stimulus, Artifact, Environment, Response và Response Measure là sáu thành phần của mỗi kịch bản.

| Thành phần | ASR-PERF-01 (Hiệu năng RAG Query) | ASR-SEC-01 (Bảo mật PII & SQLi/Injection) | ASR-AVAIL-01 (Khả năng chịu lỗi Dịch vụ AI) |
| :--- | :--- | :--- | :--- |
| **Quality Attribute** | Performance | Security | Availability |
| **Stakeholder Role** | Bác sĩ điều trị | Quản trị viên an ninh thông tin | Bác sĩ và Quản trị viên hệ thống |
| **Source** | Bác sĩ lâm sàng | Người dùng không có thẩm quyền hoặc tài khoản bị xâm nhập | Tiến trình / Dịch vụ LLM Serving nội bộ (vLLM / Ollama instance) |
| **Stimulus** | Gửi câu hỏi tra cứu phác đồ điều trị qua giao diện chat hỏi đáp RAG | Gửi câu lệnh SQLi hoặc Prompt Injection nhằm trích xuất bệnh án người khác | Dịch vụ LLM nội bộ bị mất kết nối đột ngột (unreachable / network drop) khi đang xử lý phân tích bệnh án trực tuyến (kèm tình huống bổ sung: crash do quá tải VRAM / OOM) |
| **Artifact** | Query Orchestrator, Vector DB (Qdrant), LLM Serving Gateway | API Gateway, Input Validator, PIIRedactor | Task Orchestrator, Circuit Breaker, Fallback Worker (Mô hình backup ngoại tuyến) |
| **Environment** | Giờ cao điểm khám chữa bệnh, 100 kết nối truy vấn đồng thời | Môi trường vận hành bình thường, người dùng đã đăng nhập | Đang trong phiên xử lý phân tích và tóm tắt bệnh án trực tuyến |
| **Response** | Gom mẻ truy vấn, tìm kiếm ngữ cảnh tài liệu và stream phản hồi về máy khách | Phát hiện cú pháp bất thường, chặn request ngay tại Gateway, không chuyển đến database/LLM, ghi log an ninh | Bắt lỗi mất kết nối / timeout qua heartbeat, kích hoạt Circuit Breaker tự động chuyển sang mô hình backup ngoại tuyến gọn nhẹ, không làm sập ứng dụng chính |
| **Response Measure** | TTFT <= 1.5s; tốc độ sinh >= 15 tokens/s; p95 <= 4.0s; lỗi timeout < 0.1% | Tỷ lệ rò rỉ PII: 0%; phát hiện và chặn <= 50ms; 100% sự kiện vi phạm được ghi vào Security Audit Log | Thời gian tự động chuyển sang mô hình backup ngoại tuyến <= 3.0s (chuẩn đề bài < 5s); tỷ lệ crash ứng dụng chính: 0%; thông báo cờ degraded mode <= 1.0s |
| **Risks** | Tràn bộ nhớ GPU VRAM khi lượng truy vấn đột biến vượt ngưỡng dự kiến | Kẻ tấn công sử dụng các kỹ thuật jailbreak/injection tinh vi vượt qua bộ lọc từ khóa đơn giản | Chất lượng câu trả lời từ mô hình backup CPU không chi tiết bằng mô hình chính |

---

## 4. Ràng buộc Kỹ thuật (Technical Constraints - TCs)

| Mã | Nội dung ràng buộc | Bản chất kỹ thuật & Tác động thiết kế |
| :---: | :--- | :--- |
| **TC-01** | Hạ tầng 1 GPU NVIDIA RTX 4090 (24GB VRAM). | Hệ thống bắt buộc phải chạy trên cụm server nội bộ có sẵn 1 GPU RTX 4090 với 24GB VRAM, yêu cầu sử dụng mô hình lượng tử hóa và kỹ thuật dynamic batching. |
| **TC-02** | Dữ liệu bệnh nhân tuyệt đối không ra ngoài internet. | Tuân thủ luật an toàn dữ liệu y tế (PII), toàn bộ hạ tầng xử lý phải đặt trong mạng nội bộ cô lập (air-gapped), cấm hoàn toàn các lời gọi API ra bên thứ ba. |
| **TC-03** | Sử dụng hệ sinh thái công nghệ mã nguồn mở. | Ưu tiên sử dụng PostgreSQL, Qdrant/pgvector, Ollama/vLLM và Whisper để đảm bảo tự chủ kỹ thuật và không phát sinh phí license định kỳ. |

---

## 5. Ràng buộc Kinh doanh (Business Constraints - BCs)

| Mã | Nội dung ràng buộc | Bản chất nghiệp vụ & Tác động dự án |
| :---: | :--- | :--- |
| **BC-01** | Ngân sách dự án tối đa 15,000 USD. | Toàn bộ kinh phí dự án bị giới hạn ở mức 15,000 USD, loại trừ phương án thuê cloud GPU đắt đỏ và định hướng sử dụng tối đa phần mềm nguồn mở. |
| **BC-02** | Hoàn thành và kiểm thử lâm sàng trong 4 tháng. | Dự án phải hoàn thành và vượt qua đợt kiểm thử lâm sàng trong 4 tháng để kịp tiến độ đánh giá chuẩn quốc tế của bệnh viện. |

---

## 6. Sơ đồ Ngữ cảnh Hệ thống (System Context Diagram — Chuẩn C4 Model Level 1)

### 6.1. Định vị Kiến trúc: System Context là Static Contextual View

Trong các chuẩn kiến trúc phần mềm quốc tế (CMU SEI Views and Beyond) cũng như mô hình **C4 Model (Simon Brown)**:

- **System Context Diagram** là góc nhìn **Tĩnh (Static / Structural Contextual Boundary View)**. Góc nhìn này xác định rõ ranh giới hệ thống (*System Boundary*), các tác nhân con người (*Persons / Actors*) tương tác với hệ thống, và các hệ thống bên ngoài (*External Software Systems*) cùng các giao thức tích hợp.
- **Không phải Dynamic View**: Dynamic View đặc tả luồng thông điệp thời gian thực (sequence/activity/concurrency runtime trace). System Context không biểu diễn trình tự thời gian mà định nghĩa cấu trúc ranh giới tĩnh của hệ thống trong ngữ cảnh tổ chức.
- **Cập nhật trong ArchitectureStudio**: Trong tệp dự án [`LAB.asproj`](../LAB.asproj), view `System Context` đã được chuyển chính xác vào danh mục **`Static` perspective** (thay vì `Dynamic`).

---

### 6.2. Biểu diễn C4 Context

```mermaid
C4Context
    title Sơ đồ Ngữ cảnh Hệ thống - IMRS (System Context Diagram - C4 Level 1)

    Person(patient, "Bệnh nhân", "Đối tượng được khám và điều trị; dữ liệu nhân thân và bệnh án được bảo vệ nghiêm ngặt theo luật PII")
    Person(doctor, "Bác sĩ / Nhân viên y tế", "Người dùng lâm sàng thực hiện tra cứu phác đồ, đọc gợi ý AI, tải bệnh án và ghi âm lời dặn")
    Person(admin, "Quản trị viên an ninh", "Giám sát an ninh hệ thống, kiểm soát truy cập dữ liệu PII và phân tích nhật ký kiểm toán")

    Enterprise_Boundary(hospital, "Mạng nội bộ bệnh viện (Cô lập Air-Gapped — Ràng buộc TC-02)") {
        System(imrs, "Intelligent Medical Record System (IMRS)", "Hệ thống lõi quản lý, số hóa hồ sơ y tế, trích xuất thực thể NER và tra cứu phác đồ điều trị qua AI (RAG cục bộ)")
        
        System(llm_service, "Dịch vụ LLM nội bộ", "Hệ thống con AI nội bộ: vLLM / Ollama chạy cục bộ trên 1 GPU NVIDIA RTX 4090 24GB VRAM (TC-01)")
        System(alert_channel, "Kênh cảnh báo an ninh nội bộ", "Hệ thống con nội bộ: Bắt giữ sự cố và phát cảnh báo an ninh tức thì (ASR-SEC-01)")
        
        System_Ext(his, "Hệ thống HIS / EHR & Định danh", "Hệ thống quản lý thông tin bệnh viện trung tâm, lưu trữ hồ sơ bệnh án gốc và xác thực phân quyền SSO/LDAP theo khoa phòng")
        System_Ext(clinical_kb, "Kho tài liệu phác đồ lâm sàng", "Kho phác đồ điều trị và hướng dẫn lâm sàng chuẩn mực của Bộ Y tế và Bệnh viện phục vụ lập chỉ mục RAG")
    }

    System_Ext(internet, "Internet / Cloud AI Services", "NGOÀI PHẠM VI HỆ THỐNG — Tuyệt đối cấm kết nối ra ngoài theo luật an toàn dữ liệu y tế (Ràng buộc TC-02 Air-Gapped)")

    Rel(doctor, patient, "Khám lâm sàng, ghi âm lời dặn", "Trực tiếp")
    Rel(doctor, imrs, "Tải bệnh án, hỏi đáp phác đồ", "HTTPS / Web GUI")
    Rel(admin, imrs, "Vận hành, xem nhật ký bảo mật", "HTTPS / Admin Console")

    Rel(imrs, his, "Đồng bộ bệnh án & xác thực SSO/LDAP", "HL7 / FHIR API, LDAP/OIDC")
    Rel(imrs, clinical_kb, "Đồng bộ và lập chỉ mục vector phác đồ", "REST API / gRPC")

    Rel(imrs, llm_service, "Prompt đã che PII -> Stream kết quả", "Internal HTTP / IPC (TC-01)")
    Rel(imrs, alert_channel, "Cảnh báo tấn công / sự cố LLM", "Internal Bus (ASR-SEC-01)")
    Rel(alert_channel, admin, "Thông báo cảnh báo khẩn cấp", "Notification / Internal Alert")
    %% TC-02 Air-Gapped: Tuyệt đối không có đường truyền kết nối logic hay vật lý từ IMRS ra Internet bên ngoài
```

---

### 6.3. Đặc tả C4-PlantUML (`system_context.puml`)

Mã nguồn PlantUML chuẩn C4 được lưu tại [`system_context.puml`](./diagrams/puml/system_context.puml):

```plantuml
@startuml C4_Elements
!include https://raw.githubusercontent.com/plantuml-stdlib/C4-PlantUML/master/C4_Context.puml

LAYOUT_WITH_LEGEND()

title Sơ đồ Ngữ cảnh Hệ thống - IMRS (System Context Diagram - C4 Level 1)\nHệ thống Bệnh án Thông minh (Intelligent Medical Record System - IMRS)

Person(patient, "Bệnh nhân", "Đối tượng được khám và điều trị; dữ liệu nhân thân và bệnh án được bảo vệ nghiêm ngặt theo luật PII.")
Person(doctor, "Bác sĩ / Nhân viên y tế", "Người dùng lâm sàng thực hiện tra cứu phác đồ điều trị, đọc gợi ý AI, tải lên hồ sơ bệnh án phi cấu trúc và ghi âm lời dặn.")
Person(admin, "Quản trị viên an ninh", "Giám sát an ninh hệ thống, kiểm soát truy cập dữ liệu PII và phân tích nhật ký kiểm toán (ASR-SEC-01).")

Enterprise_Boundary(hospital, "Mạng nội bộ bệnh viện (Cô lập Air-Gapped — Ràng buộc TC-02)") {
    System(imrs, "Intelligent Medical Record System (IMRS)", "Hệ thống lõi quản lý, số hóa hồ sơ y tế, trích xuất thực thể lâm sàng (NER) và hỗ trợ tra cứu phác đồ điều trị qua AI (RAG cục bộ).")
    
    System(llm_service, "Dịch vụ LLM nội bộ", "Hệ thống con AI nội bộ: vLLM / Ollama chạy mô hình cục bộ trên 1 GPU NVIDIA RTX 4090 24GB VRAM (TC-01).")
    System(alert_channel, "Kênh cảnh báo an ninh nội bộ", "Hệ thống con nội bộ: Bắt giữ sự cố và phát cảnh báo an ninh tức thì (ASR-SEC-01).")
    
    System_Ext(his, "Hệ thống HIS / EHR & Định danh", "Hệ thống quản lý thông tin bệnh viện trung tâm, lưu trữ hồ sơ bệnh án gốc và xác thực phân quyền SSO/LDAP theo khoa phòng.")
    System_Ext(clinical_kb, "Kho tài liệu phác đồ lâm sàng", "Kho phác đồ điều trị và hướng dẫn lâm sàng chuẩn mực của Bộ Y tế và Bệnh viện phục vụ lập chỉ mục RAG.")
}

System_Ext(internet, "Internet / Cloud AI Services", "NGOÀI PHẠM VI HỆ THỐNG — Tuyệt đối cấm kết nối ra ngoài theo luật an toàn dữ liệu y tế (Ràng buộc TC-02 Air-Gapped).")

Rel(doctor, patient, "Khám lâm sàng, ghi âm lời dặn", "Trực tiếp")
Rel(doctor, imrs, "Tải bệnh án, hỏi đáp phác đồ (HTTPS, giọng nói)", "HTTPS / Web GUI")
Rel(admin, imrs, "Vận hành, xem nhật ký bảo mật", "HTTPS / Admin Console")

Rel(imrs, his, "Đồng bộ bệnh án & xác thực SSO/LDAP", "HL7 / FHIR API, LDAP/OIDC")
Rel(imrs, clinical_kb, "Đồng bộ và lập chỉ mục vector phác đồ", "REST API / gRPC")

Rel(imrs, llm_service, "Prompt đã che PII → Stream kết quả", "Internal HTTP / IPC (TC-01)")
Rel(imrs, alert_channel, "Cảnh báo tấn công / sự cố LLM", "Internal Bus (ASR-SEC-01)")
Rel(alert_channel, admin, "Thông báo cảnh báo khẩn cấp", "Notification / Internal Alert")

' Ràng buộc TC-02: Hoàn toàn cấm kết nối (No connection) giữa IMRS và Internet bên ngoài
imrs ..[#red].. internet : "<color:red><b>[CẤM KẾT NỐI - TC-02 Air-Gapped]</b></color>\nFirewall chặn triệt để (Không có kết nối logic / vật lý)"

@enduml
```

---

### 6.4. Đặc tả LikeC4 DSL (`architecture.c4`)

Mã nguồn LikeC4 DSL chuẩn hóa được lưu tại [`architecture.c4`](../architecture.c4):

```c4
specification {
  element person {
    style { shape person }
  }
  element system
  element externalSystem {
    style { color muted }
  }
}

model {
  doctor = person 'Bác sĩ / Nhân viên y tế' {
    description 'Người dùng lâm sàng tra cứu phác đồ điều trị và tải lên hồ sơ bệnh án'
  }
  admin = person 'Quản trị viên an ninh' {
    description 'Giám sát an ninh, audit log dữ liệu PII và phân quyền truy cập'
  }
  hospital = system 'Bệnh viện Đa khoa' {
    imrs = system 'Intelligent Medical Record System (IMRS)' {
      description 'Hệ thống quản lý và tra cứu hồ sơ bệnh án thông minh, ứng dụng RAG cục bộ và OCR/NER'
    }
    his = externalSystem 'Hệ thống HIS / EHR Bệnh viện' {
      description 'Hệ thống thông tin bệnh viện trung tâm, lưu trữ bệnh án điện tử gốc'
    }
    clinical_kb = externalSystem 'Clinical Knowledge Base' {
      description 'Kho phác đồ điều trị và hướng dẫn lâm sàng chuẩn của bệnh viện'
    }
  }

  doctor -> imrs 'Tra cứu phác đồ và tải hồ sơ bệnh án' { technology 'HTTPS / Web GUI' }
  admin -> imrs 'Giám sát audit log và cấu hình quyền hạn' { technology 'HTTPS / Admin Console' }
  imrs -> his 'Đồng bộ và đối soát bệnh án bệnh nhân' { technology 'HL7 / FHIR API / HTTPS' }
  imrs -> clinical_kb 'Cập nhật và lập chỉ mục phác đồ điều trị' { technology 'REST API / HTTPS' }
}

views {
  view system_context of imrs {
    title 'System Context Diagram - IMRS (Static Context View - C4 Level 1)'
    include *
    autolayout tb
  }
}
```

---

### 6.5. Tệp đồ họa xuất bản (Rendered Diagram)

![System Context Diagram for IMRS](./diagrams/png/System_Context_C4_Official.png)

- **Ảnh độ phân giải cao PNG:** [`System_Context_C4_Official.png`](./diagrams/png/System_Context_C4_Official.png)
- **Tài liệu nộp chính thức (Lưu trữ):** [L1_NGUYENVANCHINH_29211165254.pdf](./assets/L1_NGUYENVANCHINH_29211165254.pdf) | [L1_NGUYENVANCHINH_29211165254.docx](./assets/L1_NGUYENVANCHINH_29211165254.docx)

---
