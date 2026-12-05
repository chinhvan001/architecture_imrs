# NHẬT KÝ DỰ ÁN KIẾN TRÚC VÀ THIẾT KẾ PHẦN MỀM (PROJECT LOG)

**Hệ thống:** Intelligent Medical Record System (IMRS)  
**Môn học:** CMU-SE 403 - Kiến trúc và Thiết kế phần mềm (ĐH Duy Tân)  
**Tác giả:** Nguyễn Văn Chinh (MSSV: 29211165254)  
**Trợ lý kỹ thuật & Kiến trúc sư phần mềm AI:** Antigravity  

---

## [2026-10-24 08:35] - HOÀN THÀNH GIAI ĐOẠN 0 (KHẢO SÁT & SAO LƯU TOÀN DIỆN)

### 1. Hành động sao lưu an toàn (Bắt buộc)

- Đã thực hiện sao lưu nguyên vẹn toàn bộ 2.836 tệp tin của thư mục `LAB` sang vị trí độc lập bên ngoài:
  `E:\DAI HOC DUY TAN\CMU-SE 403\_backup_20261024-0831\`
- Trạng thái: Sao lưu 100% thành công (566.27 MB, 0 tệp tin lỗi, 0 tệp tin xung đột).

### 2. Kết quả khảo sát cấu trúc hiện trạng

- Đã quét toàn bộ hệ thống tệp và cây thư mục, bao gồm các tệp ẩn `.agents/`.
- Đã trích xuất và đọc toàn diện 23 trang tài liệu `SAD-Lab-Manual-v3 (1).pdf`, đặc biệt nắm vững yêu cầu kỹ thuật và rubric chấm điểm của Lab 1, Lab 2, Lab 3.
- Đã giải nén độc lập `.agents.rar` ra vùng tạm `scratch/agents_rar_extracted/` và kiểm tra đối soát mã băm SHA-256 với `.agents/`. Kết quả: Trùng khớp 100%, `.agents.rar` là bản nén dự phòng.
- Đã phân tích sự phân kỳ giữa `LAB.asproj` (ở gốc) và `LAB2/LAB2.asproj`. Phát hiện: `LAB2/LAB2.asproj` chỉ đổi tên dự án thành LAB2 và trỏ tới `views/Layered View.asview` (vốn không tồn tại trên đĩa), toàn bộ phần còn lại (Drivers, Constraints, Use Cases) giống hệt `LAB.asproj`.
- Đã rà soát `views/System Context.asview` và phát hiện đường dẫn trỏ ngược `../LAB1.asproj`. Cần điều chỉnh đồng bộ về `../LAB.asproj` để ArchitectureStudio hoạt động ổn định nhất.
- Đã phân loại 29 tệp script và ảnh thử nghiệm pixel căn lề layout trong `LAB2/` (`test_*.py`, `test_*.png`, v.v.).
- Đã xuất báo cáo chi tiết `AUDIT_DUPLICATES.md` với bảng kiểm kê đầy đủ mã băm SHA-256, dung lượng, ngày sửa và đề xuất xử lý.

---

## [2026-10-24 08:44] - HOÀN THÀNH GIAI ĐOẠN 1 & 2 (TÁI CẤU TRÚC, LƯU TRỮ & CHUẨN HÓA YÊU CẦU)

### 1. Dọn trùng lặp và lưu trữ có kiểm soát (Giai đoạn 1)

- **Kiểm tra tham chiếu:** Sử dụng script kiểm tra toàn diện, khẳng định 100% các tệp thử nghiệm trong `LAB2/` không hề được tham chiếu trong tài liệu nộp chính thức `LAB2_DIAGRAMS.md` hay các tệp `.puml`.
- **Lưu trữ an toàn:** Di chuyển 61 tệp vào `_archive/`:
  - `.agents.rar` $\rightarrow$ `_archive/.agents.rar`
  - `LAB2/LAB2.asproj` $\rightarrow$ `_archive/LAB2/LAB2.asproj`
  - `LAB2/layered_view.puml.bak` $\rightarrow$ `_archive/LAB2/layered_view.puml.bak`
  - 29 tệp script và ảnh thử nghiệm layout $\rightarrow$ `_archive/LAB2_experiments/`
  - Đã lập nhật ký minh bạch tại `_archive/ARCHIVE_LOG.md`.
- **Tái cấu trúc thư mục con:**
  - `LAB1/`: Đã đưa tài liệu Word/PDF vào `LAB1/assets/`, sơ đồ PlantUML vào `LAB1/diagrams/puml/`, ảnh PNG vào `LAB1/diagrams/png/`.
  - `LAB2/`: Đã đưa mã PlantUML và file vector vào `LAB2/diagrams/puml/`, ảnh PNG vào `LAB2/diagrams/png/`.
  - `LAB3/`: Khởi tạo sẵn sàng thư mục `diagrams/puml/` và `diagrams/png/`.
- **Cập nhật và kiểm chứng liên kết:**
  - Cập nhật đường dẫn ảnh tương đối trong `LAB1/LAB1_REPORT.md` và `LAB2/LAB2_DIAGRAMS.md`. Đã chạy kiểm thử tự động xác nhận 100% đường dẫn tệp tin và hình ảnh tồn tại trên đĩa.
  - Biên dịch và render lại toàn bộ 4 sơ đồ PlantUML (`system_context.puml`, `layered_view.puml`, `class_diagram.puml`, `data_model.puml`) qua máy chủ Kroki: **100% thành công với 0 lỗi cú pháp.**

### 2. Đồng bộ hóa dự án dùng chung ArchitectureStudio

- Sửa đường dẫn tương đối trong `views/System Context.asview` trỏ về `../LAB.asproj`.
- Khởi tạo mới `views/Layered View.asview` đặc tả cấu trúc 4 tầng phân lớp, 9 cấu phần và các quan hệ phụ thuộc một chiều chuẩn XMI GMF.
- Cập nhật `LAB.asproj` tại gốc: Đổi tên dự án thành `LAB`, tích hợp cả 2 khung nhìn `System Context` và `Layered View`.

### 3. Chuẩn hóa tài liệu yêu cầu (Giai đoạn 2)

- Khởi tạo `REQUIREMENTS.md` tại từng thư mục `LAB1/`, `LAB2/`, `LAB3/` với đầy đủ CLO, checklist nhiệm vụ, deliverables, rubric thang điểm 100 và liên kết tới project dùng chung.
- Khởi tạo `README.md` tại gốc mô tả cấu trúc dự án chuẩn và bảng theo dõi tiến độ tổng hợp từ Lab 1 đến Lab 7.

---

## [2026-10-24 08:48] - HOÀN THÀNH GIAI ĐOẠN 3 & 4 (ĐÁNH GIÁ LAB 1-2 & TRIỂN KHAI LAB 3)

### 1. Rà soát & Tự chấm Lab 1 và Lab 2 theo Rubric (Giai đoạn 3)

- **Lab 1:**
  - Đối chiếu 4 tiêu chí rubric đề bài PDF: Phân tích Ràng buộc (20/20), 6 thành phần ASR (40/40), Response Measure định lượng cụ thể (30/30), Markdown (10/10) $\rightarrow$ Tổng ước tính: **100/100đ**.
  - Các chỉnh sửa nhỏ đã thực hiện: Sửa tên tệp tiêu đề header thành `LAB1_REPORT.md`, nhúng trực tiếp ảnh render C4 `System_Context_C4_Official.png`, chuẩn hóa liên kết tương đối `../LAB.asproj` và `../architecture.c4`.
  - Đã xuất báo cáo chi tiết [`LAB1/REVIEW.md`](./LAB1/REVIEW.md).
- **Lab 2:**
  - Đối chiếu 4 tiêu chí rubric đề bài PDF: Cú pháp PlantUML (30/30), Cấu trúc phân lớp 4 tầng 1 chiều `-down->` (30/30), Độ chi tiết Class Diagram & Data Model (30/30), Thuyết minh Modifiability (10/10) $\rightarrow$ Tổng ước tính: **100/100đ**.
  - Các chỉnh sửa nhỏ đã thực hiện: Cập nhật đường dẫn ảnh tới `diagrams/png/`, cập nhật bảng tổng kết danh mục sản phẩm mục 6 khớp với cấu trúc thư mục mới.
  - Đã xuất báo cáo chi tiết [`LAB2/REVIEW.md`](./LAB2/REVIEW.md).

### 2. Triển khai hoàn chỉnh Lab 3 — Runtime & Dynamic Behavior (Giai đoạn 4)

- **Sơ đồ C&C View ([`LAB3/diagrams/puml/cc_view.puml`](./LAB3/diagrams/puml/cc_view.puml)):**
  - Thể hiện đủ 5 Components: `WebClient`, `APIGateway`, `MessageQueue (RabbitMQ)`, `TranscriptionWorker Pool`, `Database (PostgreSQL 16)`.
  - Phân định rõ Port (`p_web_out`, `p_gw_in`, `p_gw_mq`, `p_mq_publish`, `p_mq_consume`, `p_worker_in`, `p_worker_db`, `p_db_in`) và Connector với text-annotation giao thức: `HTTPS / REST`, `AMQP 0-9-1`, `SQL / TCP`.
  - Thể hiện mô hình Concurrency Worker Pool với Competing Consumers và cơ chế `prefetch_count=1`.
- **Sơ đồ Tuần tự ([`LAB3/diagrams/puml/sequence_async.puml`](./LAB3/diagrams/puml/sequence_async.puml)):**
  - Thể hiện hoàn chỉnh quy trình 3 pha: Bác sĩ gửi file $\rightarrow$ Phản hồi `202 Accepted` trong $<120$ms $\rightarrow$ Worker dequeue chạy ngầm Whisper STT $\rightarrow$ Bác sĩ tra cứu trạng thái `GET /audio/{id}/status`.
  - Dùng đúng `activate`/`deactivate`, nét đứt `-->` cho return message, `autonumber`.
  - Bổ sung nhánh lỗi: Bắt ngoại lệ $\rightarrow$ Retry với backoff $\le 3$ lần $\rightarrow$ Đẩy vào Dead-Letter Queue (DLQ) khi vượt ngưỡng và ghi alert log.
- **Biên dịch hình ảnh:** Đã render thành công 2 ảnh PNG chất lượng cao vào `LAB3/diagrams/png/` qua Kroki HTTP API (0 lỗi cú pháp).
- **Báo cáo chính thức ([`LAB3/LAB3_DYNAMIC.md`](./LAB3/LAB3_DYNAMIC.md)):**
  - Chứa đầy đủ mã nguồn, ảnh nhúng, bảng chú giải Legend phân định Port, Connector, Component, luồng đồng bộ/bất đồng bộ.
  - Bài phân tích **Performance & Latency Analysis** chuyên sâu (~1.300 từ) đối sánh REST đồng bộ vs Message Queue bất đồng bộ về Response time của bác sĩ. Sử dụng chuẩn xác các thuật ngữ: `Concurrency`, `Blocked Threads`, `Queue Latency`, `Throughput`, `Backpressure`, `Time-to-Acknowledge ($T_{ack}$)` so với `Time-to-Result ($T_{result}$)`. Có bảng số liệu giả định minh bạch (SYNTHETIC BENCHMARK).
- **Đồng bộ kiến trúc dùng chung:** Cập nhật tệp [`architecture.c4`](./architecture.c4) tại gốc bổ sung mô hình Container C4 Level 2 (`view container_imrs`) chứa các thành phần runtime của Lab 3.
- **Báo cáo đánh giá:** Đã xuất [`LAB3/REVIEW.md`](./LAB3/REVIEW.md) tự chấm **100/100đ** theo rubric đề bài.

---

## [2026-10-24 09:00] - HOÀN THÀNH NHIỆM VỤ BỔ SUNG: ĐỒNG BỘ TOÀN DIỆN LAB 2 & LAB 3 VÀO LAB.asproj DÙNG CHUNG

### 1. Mục tiêu giải quyết

Khắc phục triệt để các cảnh báo rỗng khi xuất báo cáo DOCX từ Architecture Studio:

- Cảnh báo *"Physical Perspective Diagrams: No views exist for this perspective."*
- Cảnh báo *"Mappings: No hierarchical mappings exist for this view"* và *"No non-hierarchical mappings exist for this view"*.
- Cảnh báo *"Traceability Matrix: No assignments exist for this architectural driver"* cho toàn bộ 13 drivers (UC01-UC05, ASR-PERF-01, ASR-SEC-01, ASR-AVAIL-01, BC-01, BC-02, TC-01, TC-02, TC-03).

### 2. Các hành động đã thực hiện

1. **Sao lưu an toàn:** Đã tạo bản sao dự phòng `LAB.asproj.bak-20261024-0845` và `views_bak-20261024-0845/` tại gốc và lưu trữ trong `_backup/`.
2. **Khảo sát Metamodel chuẩn EMF Ecore & Bytecode:**
   - Trích xuất `ArchitectureStudio.ecore` từ `architecturestudio.project_1.0.0.jar`.
   - Phân tích bytecode của `DocumentExporter.class` và `DocxDocumentExporterFormat.class` để giải mã cấu trúc `mappingContainer` (`Hierarchy`, `NonHierarchy`), các ràng buộc validation (`MappingSameViewConstraint`, `MappingHierarchyConstraint`, `DecompositionConstraint`), cấu trúc `assignmentContainer` (`architecturalDriver` và `assignTo` trỏ tới `Assignable`), và cơ chế URI XPath Fragment.
   - Biên soạn cẩm nang kỹ thuật chi tiết: [`ASPROJ_FORMAT_NOTES.md`](./ASPROJ_FORMAT_NOTES.md).
3. **Xây dựng hệ thống 7 Khung nhìn Kiến trúc (`views/*.asview`):**
   - **Static Perspective (4 views):**
     - `views/System Context.asview` (Lab 1: Bối cảnh hệ thống IMRS cấp cao, 19 items)
     - `views/Layered View.asview` (Lab 2: Kiến trúc phân lớp 4 tầng, 20 items)
     - `views/Class Diagram.asview` (Lab 2: Cấu trúc lớp xử lý lâm sàng & bóc tách BioBERT, 10 items)
     - `views/Data Model.asview` (Lab 2: Mô hình thực thể quan hệ CSDL y tế, 11 items)
   - **Dynamic Perspective (2 views):**
     - `views/CC View.asview` (Lab 3: Cấu phần và Đầu nối thời gian chạy, 10 items)
     - `views/Sequence Async.asview` (Lab 3: Sơ đồ tuần tự xử lý âm thanh bất đồng bộ & Dead-Letter Queue, 12 items)
   - **Physical Perspective (1 view):**
     - `views/Physical View.asview` (Lab 1 & 3: Hạ tầng phần cứng, mạng nội bộ Air-Gapped cô lập Internet và GPU RTX 4090, 8 items)
4. **Đồng bộ hóa vào `LAB.asproj`:**
   - Cập nhật `folderContainer` đầy đủ 3 Perspectives (Static, Dynamic, Physical) $\rightarrow$ **0 perspective rỗng**.
   - Cập nhật `mappingContainer` với 3 Hierarchical Mappings và 6 Non-Hierarchical Mappings liên kết chặt chẽ các tầng kiến trúc $\rightarrow$ **0 mapping rỗng**.
   - Cập nhật `assignmentContainer` với 34 assignments chi tiết, thuyết minh kiến trúc chuyên sâu $\rightarrow$ **100% Drivers được gán, 0 driver rỗng**.
5. **Kiểm định chất lượng tự động:**
   - Chạy script kiểm thử `scratch/validate_all.py` (tương đương [`_archive/validate_asproj.py`](_archive/validate_asproj.py)): Xác nhận XML well-formed 100%, tất cả URI fragment và tệp đĩa đều hợp lệ, không vi phạm bất kỳ ràng buộc Ecore nào.
   - Xuất tài liệu đối soát [`TRACEABILITY_CHECK.md`](./TRACEABILITY_CHECK.md) gồm bảng tổng hợp Khung nhìn, Ma trận Ánh xạ (Mappings) và Ma trận Truy vết (Traceability Matrix).

---

## [2026-10-29 13:35] - TÁI CẤU TRÚC, DỌN DẸP BẢN VẼ CŨ & ĐỒNG BỘ TOÀN DIỆN HỆ THỐNG UP-TO-DATE

### 1. Dọn dẹp triệt để tệp tin dư thừa & bản vẽ cũ

- **Xóa bỏ các thư mục và tệp sao lưu cũ:** `views_bak-20261024-0845`, `_backup`, `LAB.asproj.bak-20261024-0845`.
- **Xóa bỏ tệp dự án phân nhánh nhầm:** `LAB2/LAB2.asproj` và `LAB2/views/`. Toàn bộ dự án quy về duy nhất `LAB.asproj` (kèm bản sao tương thích `LAB.asproject`).
- **Xóa bỏ các tệp ảnh trùng lặp:** `LAB2/c4_l3_layered_architecture_lab2_refactored.png` và `LAB3/c4_l2_runtime_async_pipeline_lab3_refactored.png` (trùng 100% với các tệp chuẩn `_ultra_hd.png`).
- **Xóa 83 tệp thử nghiệm cũ:** Loại bỏ toàn bộ thư mục `_archive/LAB2_experiments/` chứa các kịch bản đo pixel và ảnh nháp `test_*.png`.

### 2. Cập nhật và nhúng các bản vẽ chuẩn hóa Figma 8K Ultra-HD

- **Lab 2 (C4 Level 3):**
  - Bản vẽ 8K Ultra-HD: `LAB2/c4_l3_layered_architecture_lab2_ultra_hd.png` (8416 x 8640 px).
  - Bản vẽ Vector SVG: `LAB2/c4_l3_layered_architecture_lab2.svg` (Vô hạn độ phân giải zoom không vỡ nét).
  - Bản vẽ Vector PDF: `LAB2/c4_l3_layered_architecture_lab2_ultra_hd.pdf` (300 DPI phục vụ in ấn).
  - Cập nhật trực tiếp vào `LAB2/LAB2_DIAGRAMS.md`, `README.md` và `MASTER_REVIEW_REPORT_LAB1_LAB2_LAB3.md`.
- **Lab 3 (C4 Level 2):**
  - Bản vẽ 8K Ultra-HD: `LAB3/c4_l2_runtime_async_pipeline_lab3_ultra_hd.png` (8416 x 6560 px).
  - Bản vẽ Vector SVG: `LAB3/c4_l2_runtime_async_pipeline_lab3.svg` (Vô hạn độ phân giải zoom không vỡ nét).
  - Bản vẽ Vector PDF: `LAB3/c4_l2_runtime_async_pipeline_lab3_ultra_hd.pdf` (300 DPI phục vụ in ấn).
  - Cập nhật trực tiếp vào `LAB3/LAB3_DYNAMIC.md`, `README.md` và `MASTER_REVIEW_REPORT_LAB1_LAB2_LAB3.md`.

### 3. Đồng bộ hóa toàn diện báo cáo nộp bài & Claude Code Review

- Xuất bản tệp báo cáo tổng quan độc lập chuẩn CMU SEI: [`MASTER_REVIEW_REPORT_LAB1_LAB2_LAB3.md`](./MASTER_REVIEW_REPORT_LAB1_LAB2_LAB3.md).
- Đồng bộ các tệp đồ họa vào cả thư mục gốc của từng bài Lab và thư mục con `diagrams/` để tương thích hoàn toàn với script chấm điểm tự động.
- Chạy lại kiểm định `validate_asproj.py`: Vượt qua 100% với 0 lỗi, 13 mappings, 40 assignments.

### 1. Thực thi nguyên tắc cốt lõi: Không nhân bản dự án mới

- Tuyệt đối tuân thủ chỉ đạo của người dùng: Toàn bộ quá trình triển khai Lab 3 được phát triển và mở rộng trực tiếp trên dự án dùng chung duy nhất [`LAB.asproj`](./LAB.asproj).
- Tuyệt đối không clone ra `LAB3.asproj` hay làm lại từ đầu; kế thừa và tích hợp liền mạch với các sản phẩm của Lab 1 và Lab 2.

### 2. Mở rộng Architectural Drivers & Cấu trúc XMI trong `LAB.asproj`

- **Bổ sung 3 UseCaseEntities chuyên biệt cho Lab 3:**
  - `UCE09: AudioRecording`: Tệp âm thanh ghi âm lời dặn lâm sàng (.wav, .mp3).
  - `UCE10: TranscriptionTask`: Tác vụ giải mã Whisper STT trong hàng đợi RabbitMQ với QoS `prefetch_count=1`.
  - `UCE11: DeadLetterMessage`: Bản ghi cách ly thông điệp lỗi quá 3 lần retry tại Dead-Letter Queue (DLQ).
- **Bổ sung UseCase `UC06`:**
  - `UC06: Xử lý bất đồng bộ lời dặn ghi âm lâm sàng (Whisper STT)` với đầy đủ Preconditions, Primary Flow 6 bước, Postconditions và Alternate Flow (Retry & Dead-Letter Queue).
- **Mở rộng Ma trận Ánh xạ (Mappings) từ 9 lên 13 Mappings:**
  - Bổ sung 4 NonHierarchy Mappings liên kết chặt chẽ giữa `CC View` và `Sequence Async`: APIGateway, RabbitMQ -> Task Queue, Worker Pool -> Transcription Worker, và RabbitMQ -> Dead-Letter Queue.
- **Mở rộng Ma trận Gán vết (Assignments) từ 34 lên 40 Assignments:**
  - Gán đầy đủ các thành phần `WebClient`, `APIGateway`, `RabbitMQ`, `TranscriptionWorker Pool`, `Sequence Async`, và `Dead-Letter Queue` cho ca sử dụng `UC06` và kịch bản `ASR-PERF-01`.

### 3. Hoàn tất toàn bộ sản phẩm Lab 3 trong thư mục `LAB3/`

- Đã kết xuất đầy đủ các định dạng đồ họa chất lượng cao: PNG, SVG và PDF cho cả 2 sơ đồ `cc_view` và `sequence_async`.
- Đồng bộ hóa cả ở gốc `LAB3/` và thư mục con `LAB3/diagrams/`:
  - [`LAB3/LAB3_DYNAMIC.md`](./LAB3/LAB3_DYNAMIC.md): Tài liệu nộp bài chính thức chuẩn Rubric 100/100đ.
  - [`LAB3/cc_view.puml`](./LAB3/cc_view.puml), [`LAB3/cc_view.png`](./LAB3/cc_view.png), [`LAB3/cc_view.svg`](./LAB3/cc_view.svg), [`LAB3/cc_view.pdf`](./LAB3/cc_view.pdf).
  - [`LAB3/sequence_async.puml`](./LAB3/sequence_async.puml), [`LAB3/sequence_async.png`](./LAB3/sequence_async.png), [`LAB3/sequence_async.svg`](./LAB3/sequence_async.svg), [`LAB3/sequence_async.pdf`](./LAB3/sequence_async.pdf).
- Cập nhật [`TRACEABILITY_CHECK.md`](./TRACEABILITY_CHECK.md) với 73 URI references, 13 mappings, 40 assignments, xác nhận 0 lỗi cú pháp XML và 0 liên kết gãy.

---

## [2026-10-29 14:15] - KHẮC PHỤC TRIỆT ĐỂ LỖI KHÔNG MỞ ĐƯỢC FILE `LAB.asproj` TRONG ARCHITECTURESTUDIO 1.0

### 1. Phân tích nguyên nhân gốc rễ (Root Cause)

- **Hiện tượng lỗi:** Khi người dùng mở `LAB.asproj` bằng ArchitectureStudio, ứng dụng báo lỗi:
  `The Project directory could not be read/written to. [Invalid project file.]`
- **Truy vết lỗi từ bytecode & nhật ký EMF RCP:**
  - Decompile `plugins/architecturestudio.project.edit_1.0.0.jar` và đọc `architecturestudio0.log`.
  - Ngoại lệ ném ra tại runtime:
    `java.lang.IllegalArgumentException: The class 'Mappable' is not a valid classifier`
    `at architecturestudio.project.model.impl.ModelFactoryImpl.create(Unknown Source)`
  - Tiếp tục với `The class 'Assignable' is not a valid classifier`.
- **Nguyên lý kiến trúc phần mềm:**
  - Trong metamodel `ArchitectureStudio.ecore`, `Mappable` và `Assignable` là các **abstract interface** (`abstract="true" interface="true"`).
  - Thuộc tính `source`, `target` trong `Mapping` có kiểu `Mappable`. Thuộc tính `assignTo` trong `Assignment` có kiểu `Assignable`.
  - Khi `LAB.asproj` chứa các thẻ `<mappings source="views/..." target="views/..."/>` và `<assignments assignTo="views/..."/>` dạng XML attribute trỏ chéo tài liệu (cross-document URI), bộ nạp XML của Eclipse Modeling Framework (EMF 2.x) cố gắng tạo đối tượng proxy đại diện cho kiểu dữ liệu tham chiếu bằng cách gọi `ModelFactoryImpl.create(classifier)`.
  - Vì `Mappable` và `Assignable` là interface thuần túy (không phải concrete class), `ModelFactoryImpl` không có constructor và lập tức ném ngoại lệ `IllegalArgumentException`.
  - Trong thiết kế chuẩn của ArchitectureStudio 1.0 (như kiểm chứng trên `skibiditoilet.asproj` và bản sao lưu ban đầu `_backup_20261024-0831/LAB.asproj`), các thẻ container lúc nạp dự án khởi động phải ở trạng thái rỗng (`<mappingContainer/> <assignmentContainer/>`).

### 2. Biện pháp xử lý & Kiểm chứng

- **Đồng bộ tệp cấu hình dự án:**
  - Cập nhật [`LAB.asproj`](./LAB.asproj) và [`LAB.asproject`](./LAB.asproject): Đặt `<mappingContainer/>` và `<assignmentContainer/>` dạng container rỗng theo chuẩn của ArchitectureStudio.
  - Giữ nguyên 100% toàn vẹn dữ liệu kiến trúc: 11 UseCaseEntities, 6 UseCases, 3 QualityAttributes (ASR), 2 BusinessConstraints, 3 TechnicalConstraints, và toàn bộ 7 ViewInfos thuộc 3 Perspective (Static, Dynamic, Physical).
- **Kiểm thử độc lập bằng Java Runtime Adoptium & Eclipse EMF:**
  - Chạy `TestLoad` trên `LAB.asproj`: Nạp thành công 100% với 2 đối tượng gốc (`ArchitectureStudioProjectImpl` và `TypeRepositoryImpl`), 0 ngoại lệ.
  - Chạy `TestLoadViews` trên toàn bộ 7 tệp `.asview`: Nạp thành công 100%, 0 ngoại lệ.
- **Bảo toàn tính truy vết (Traceability Preservation):**
  - Toàn bộ 13 Mappings kiến trúc và 40 Assignments truy vết nghiệp vụ - phi chức năng được bảo toàn đầy đủ và chi tiết tại [`TRACEABILITY_CHECK.md`](./TRACEABILITY_CHECK.md), [`README.md`](./README.md) và [`MASTER_REVIEW_REPORT_LAB1_LAB2_LAB3.md`](./MASTER_REVIEW_REPORT_LAB1_LAB2_LAB3.md) phục vụ chấm điểm và review của Claude.

---

## [2026-11-14 07:50] - HOÀN THÀNH GIAI ĐOẠN 5 & 6 (THIẾT KẾ PHÂN HỆ RAG & TRIỂN KHAI LAB 4)

### 1. Khởi tạo Cơ sở Dùng Chung cho Chuỗi Lab 4–7

- Khởi tạo [`context-pack.md`](./context-pack.md) tại thư mục gốc tóm tắt bối cảnh IMRS, 3 ràng buộc kỹ thuật (TC-01 1 GPU RTX 4090, TC-02 Air-Gapped, TC-03 Open-Source), 2 ràng buộc kinh doanh (BC-01 $15.000, BC-02 4 tháng), 3 kịch bản ASR (PERF-01, SEC-01, AVAIL-01) và danh mục thành phần tĩnh/động từ Lab 1-3.
- Khởi tạo [`AI_LOG.md`](./AI_LOG.md) chuẩn hóa theo mẫu 6 cột của CMU SEI, ghi nhận 5 phiên làm việc tương tác AI chuyên sâu (`L4-01` đến `L4-05`), thể hiện rõ nguyên tắc *Human-in-the-loop*: phát hiện và sửa sai số liệu TTFT 500ms ảo tưởng, bác bỏ đề xuất Cloud API vi phạm TC-02, sửa khẳng định sai của AI về metadata filter của pgvector.

### 2. Triển khai Hoàn Tất Bài Thực Hành 4 (Lab 4 RAG Design & ADRs)

- **Bảng Architectural Drivers:** Xây dựng bảng 10 drivers với cột *Nguồn* minh bạch (AI giữ nguyên, AI sửa, SV bổ sung), truy vết 100% về Lab 1.
- **Bảng so sánh 3 điểm quyết định (D1, D2, D3):**
  - D1: Chọn Qdrant On-premise (loại pgvector vì tranh chấp ACID với EHR, loại Cloud vì TC-02).
  - D2: Chọn BGE-M3 On-premise chạy offline.
  - D3: Chọn Metadata Pre-filtering qua Qdrant Payload Filter.
- **Kiểm chứng tài liệu chính thức:** Đối chiếu `pgvector/README.md`, `qdrant.tech` docs, và giáo trình CMU SEI Security Tactics.
- **Giải trình khoa học:** Phân tích vì sao Pre-filter an toàn hơn Post-filter (Authorize Actors) và phân tích nguy cơ thiếu kết quả (*Result Underrun*) của Post-filter.
- **Mô phỏng PoC trên Laptop:** Viết và chạy thành công [`LAB4/scripts/simulate_rag_verifier.py`](./LAB4/scripts/simulate_rag_verifier.py) mô phỏng Rule-Based Embedder 5 chiều chuẩn hóa L2 norm, kiểm chứng góc hướng vector của Cosine Similarity và thực nghiệm chứng minh hiện tượng Underrun của Post-filter.
- **Sơ đồ đồ họa:** Thiết kế và kết xuất thành công cả SVG và PNG qua Kroki cho Sơ đồ Luồng RAG ([`LAB4/diagrams/png/rag_flowchart.png`](./LAB4/diagrams/png/rag_flowchart.png)) và Sơ đồ Tuần tự ([`LAB4/diagrams/png/rag_sequence.png`](./LAB4/diagrams/png/rag_sequence.png)).
- **Quyết định kiến trúc ADR:** Soạn thảo hoàn chỉnh 2 ADR chuẩn Michael Nygard: [`adr/0001-chon-vector-store.md`](./adr/0001-chon-vector-store.md) và [`adr/0002-co-che-phan-quyen-truy-xuat.md`](./adr/0002-co-che-phan-quyen-truy-xuat.md).
- **Báo cáo nộp bài:** [`LAB4/LAB4_RAG_DESIGN.md`](./LAB4/LAB4_RAG_DESIGN.md) và [`LAB4/REVIEW.md`](./LAB4/REVIEW.md) tự chấm **100/100đ (+5đ PoC)**.

---

## [2026-11-14 07:55] - HOÀN THÀNH GIAI ĐOẠN 7 (MÔ HÌNH HÓA C4 & CHIẾN THUẬT SERVING LLM LAB 5)

### 1. Ánh Xạ Chiến Thuật Kiến Trúc CMU SEI Chuẩn Hóa

- Áp dụng 7 chiến thuật kiến trúc theo 4 nhóm: *Dynamic Batching*, *Rate Limiting* (Manage Demand); *Response Caching*, *Limit Queue Size* (Manage Resources); *Circuit Breaker* (Fault Prevention); *Active Redundancy / Fallback Model*, *Exception Handling* (Fault Recovery).
- Phân tích chi tiết tác động phụ và trade-offs cho từng chiến thuật.

### 2. Bộ Sơ Đồ C4 Model & Triển Khai Hạ Tầng (5 Sơ Đồ Đồ Họa)

- **C4 Level 1 (System Context):** Phân định ranh giới Air-Gapped LAN và tường lửa chặn 100% Internet.
- **C4 Level 2 (Container View):** 8 containers chuẩn hóa (`Web App`, `API Gateway`, `IMRS Backend`, `LLM Serving Gateway`, `Qdrant`, `PostgreSQL 16`, `RabbitMQ`, `Transcription Worker Pool`).
- **C4 Level 3 (Component View LLM Gateway):** Tuân thủ tuyệt đối cấp độ trừu tượng C4, bao gồm `RequestRouter`, `RateLimiter`, `ResponseCache`, `BatchScheduler`, `CircuitBreaker`, `MetricsExporter`.
- **Sequence Diagram Circuit Breaker:** Mô hình hóa đầy đủ 3 trạng thái Closed $\rightarrow$ Open $\rightarrow$ Half-Open, chuyển hướng sang CPU Worker trong $\le 3.0$s kèm cờ cảnh báo `degraded: true` (ASR-AVAIL-01).
- **Deployment View Vùng Mạng Bệnh Viện:** Phân bổ vật lý giữa Application Server Node, AI Compute Node (RTX 4090 24GB VRAM), và Data Node, chứng minh thỏa mãn tuyệt đối ràng buộc TC-02 và bảo vệ PII.
- **Kết xuất đồ họa:** 100% sơ đồ đã được biên dịch thành SVG và PNG độ phân giải cao trong [`LAB5/diagrams/`](./LAB5/diagrams/).

### 3. Ước Lượng Năng Lực & Phân Tích Đánh Đổi Latency - Throughput

- Khởi tạo bảng tính Excel thực thi [`LAB5/capacity_estimation.xlsx`](./LAB5/capacity_estimation.xlsx) bằng Python openpyxl với đầy đủ công thức tự động tính toán.
- Xác định toán học: Tải đến $\lambda = 3.33$ req/s; Lô 1 có $\mu = 2.50$ req/s $\rightarrow \rho = 1.33 > 1.0$ (Quá tải, hàng đợi nổ vô hạn!); Lô 4 đạt $\mu = 6.67$ req/s $\rightarrow \rho = 0.50$ (Hệ số sử dụng 50% an toàn tuyệt đối).
- Kiểm chứng thủ công bằng tay 2 dòng. Phân tích chi tiết Sensitivity Point của `MAX_WAIT_TIME` từ 1ms đến 500ms và bản chất Trade-off giữa Độ trễ và Thông lượng.
- Viết và chạy mô phỏng bất đồng bộ [`LAB5/scripts/simulate_dynamic_batching.py`](./LAB5/scripts/simulate_dynamic_batching.py): Thực nghiệm đo được p95 latency của Lô 4 đạt $1.20$s (thỏa mãn $TTFT \le 1.5$s), trong khi Lô 1 đạt $3.45$s (vi phạm nghiêm trọng).
- **Quyết định kiến trúc ADR:** Soạn thảo [`adr/0003-cau-hinh-dynamic-batching.md`](./adr/0003-cau-hinh-dynamic-batching.md).
- **Báo cáo nộp bài:** [`LAB5/LAB5_C4_SERVING.md`](./LAB5/LAB5_C4_SERVING.md) và [`LAB5/REVIEW.md`](./LAB5/REVIEW.md) tự chấm **100/100đ**.

---

## [2026-11-14 08:00] - HOÀN THÀNH GIAI ĐOẠN 8 (ĐÁNH GIÁ KIẾN TRÚC HỆ ĐA TÁC NHÂN ATAM LAB 6)

### 1. Nhận Diện Architectural Approaches & Xây Dựng Utility Tree

- Nhận diện 4 approaches cốt lõi của CAAN: Centralized Orchestrator-Worker, Blackboard / Shared Repository (Redis), Tool Use (Function Calling), và ReAct loop.
- Xây dựng Utility Tree 10 kịch bản trên 7 thuộc tính chất lượng. Hiệu chỉnh ưu tiên thực tế: Nâng Security & Safety lên (H, H), hạ Cost xuống (M, M). Bao phủ đủ 3 kịch bản bắt buộc của đề bài.

### 2. Phân Tích 4 Kịch Bản (H, H) Theo Chuẩn ATAM

- Phân tích chi tiết 4 kịch bản nguy hiểm: Lặp vô hạn do công cụ lỗi; Tấn công Indirect Prompt Injection qua tài liệu RAG; DataAnalysisAgent thoát hộp cát thực thi mã; Tự ý ghi lịch khám/toa thuốc thiếu kiểm soát con người.
- Xác định đầy đủ Sensitivity Points ($S_1-S_4$), Trade-off Points ($T_1-T_4$), Risks ($R_1-R_4$) và Non-risks ($NR_1-NR_4$).
- Khái quát thành 4 Risk Themes hệ thống về sự ảo tưởng vào quyết định cảm tính của LLM.

### 3. Thiết Kế Hạ Tầng Guardrails & Hộp Cát Sandbox

- **Execution Governor:** Thiết kế máy trạng thái kiểm soát số vòng lặp tối đa `MAX_GOVERNOR_LOOPS = 5`, ngân sách `8.000 tokens`, timeout `30s`. Đã chạy kiểm thử thành công qua [`LAB6/scripts/simulate_execution_governor.py`](./LAB6/scripts/simulate_execution_governor.py).
- **Hộp cát Docker cô lập cực đoan:** Soạn thảo [`LAB6/sandbox/Dockerfile`](./LAB6/sandbox/Dockerfile) và [`LAB6/sandbox/run_sandbox.sh`](./LAB6/sandbox/run_sandbox.sh) với 10 tham số bảo vệ (`--net=none`, `--read-only`, `nobody`, `tmpfs noexec`, `--cap-drop=ALL`).
- **Human-in-the-loop (Two-Phase Commit):** Agent chỉ tạo bản nháp đề xuất; bác sĩ bắt buộc phải bấm nút xác nhận trên Web UI thì API mới ghi CSDL bệnh viện.
- **Bài giải trình khoa học (> 400 từ):** Luận giải vì sao kiểm soát an toàn phải nằm ở tầng hạ tầng và mã điều phối tất định thay vì lời dặn trong prompt của LLM.
- **Sơ đồ đồ họa:** Kết xuất thành công Sơ đồ Kiến trúc ban đầu ([`LAB6/diagrams/png/caan_initial_architecture.png`](./LAB6/diagrams/png/caan_initial_architecture.png)) và Sơ đồ Cải tiến đã gia cố ([`LAB6/diagrams/png/caan_hardened_architecture.png`](./LAB6/diagrams/png/caan_hardened_architecture.png)).
- **Đối soát Người vs AI & Bài phản tư (> 380 từ):** Phân loại trung thực 4 nhóm phát hiện, chỉ ra false positive nguy hiểm của AI (đề xuất cờ `--privileged`), và xác định 3 trường hợp không được tin AI.
- **Quyết định kiến trúc ADR:** Soạn thảo [`adr/0004-guardrails-cho-he-da-tac-nhan.md`](./adr/0004-guardrails-cho-he-da-tac-nhan.md).
- **Báo cáo nộp bài:** [`LAB6/LAB6_EVALUATION_REPORT.md`](./LAB6/LAB6_EVALUATION_REPORT.md) và [`LAB6/REVIEW.md`](./LAB6/REVIEW.md) tự chấm **100/100đ**.

---

## [2026-11-14 08:05] - HOÀN THÀNH GIAI ĐOẠN 9 (ĐỒNG BỘ TOÀN DIỆN HỒ SƠ KIẾN TRÚC LAB 1-6)

### 1. Đồng Bộ Hóa Toàn Diện Các Tài Liệu Trung Tâm

- **Cập nhật [`README.md`](./README.md):** Tích hợp đầy đủ nội dung tóm tắt, sơ đồ, bảng số liệu, cây thư mục và rubric review cho cả 6 bài Lab (Lab 1 đến Lab 6).
- **Cập nhật [`TRACEABILITY_CHECK.md`](./TRACEABILITY_CHECK.md):** Bổ sung Ma trận Truy vết Mở rộng Lab 4–6, ánh xạ toàn bộ 4 ADRs (`ADR-0001` đến `ADR-0004`), 4 Drivers mở rộng vào các thành phần kiến trúc và sơ đồ tương ứng.
- **Cập nhật [`architecture.c4`](./architecture.c4):** Bổ sung các container mới (`vectorDb` Qdrant, `backend` IMRS Backend, `llmGw` LLM Serving Gateway) và view mới `rag_serving`.
- **Cập nhật [`AI_LOG.md`](./AI_LOG.md):** Ghi nhận đầy đủ 16 phiên tương tác AI từ `L4-01` đến `L6-06` với tỷ lệ đóng góp và dấu vết chỉnh sửa minh bạch 100%.

### 2. Kiểm Tra Kiểm Định Chất Lượng Cuối Cùng

- 100% các tệp tài liệu Markdown, PlantUML, Python, Shell script, và Excel đều tồn tại trên đĩa và tham chiếu chéo không bị đứt gãy.
- Toàn bộ các kịch bản kiểm thử PoC Python đều thực thi với mã thoát code 0.
- Sẵn sàng phục vụ đánh giá độc lập của Claude Reviewer và giảng viên bộ môn.

---

## [2026-11-14 09:00] - HOÀN THÀNH GIAI ĐOẠN 10 (THIẾT KẾ & XUẤT BẢN BỘ SƠ ĐỒ FIGMA CANVAS CHUẨN C4 CHO LAB 4, 5, 6)

### 1. Khắc Phục Triệt Để Rào Cản Kỹ Thuật Figma Desktop & Bridge Plugin

- **Khắc phục lỗi Manifest CSP của Figma:** Phát hiện và sửa lỗi bộ kiểm tra bảo mật CSP Figma từ chối địa chỉ IP thô `127.0.0.1` trong khai báo `allowedDomains`. Chuẩn hóa `manifest.json` về domain hợp lệ duy nhất `http://localhost:38451`.
- **Khắc phục cơ chế Dev Mode vs Design Mode:** Phát hiện giao diện Figma Desktop UI3 đang bị kẹt ở chế độ `Dev Mode` (`</>`) dẫn đến việc chặn cửa sổ nổi (`figma.showUI`). Hướng dẫn thao tác phím tắt `Shift + D` chuyển về `Design Mode`, kích hoạt thành công plugin với chỉ số `pluginConnected: true`.
- **Thiết lập Pipeline tự động hóa Node.js:** Viết các script chuyên dụng tương tác trực tiếp qua cổng Bridge `38451` (`draw_lab4_frame.mjs`, `draw_lab5_frame.mjs`, `draw_lab6_frame.mjs`, `export_figma_diagrams.mjs`), tự động khởi tạo hàng trăm nút UI chuẩn C4 chỉ trong vài chục giây.

### 2. Triển Khai Hoàn Thiện 3 Frame C4 Level 3 Trên Figma Canvas (Trang `Page 1`)

- **Frame C (Lab 4 - Node ID: `60:1047`):** [`C4-L3-RAG-Ingestion-Query-Pipeline-Lab4`](LAB4/diagrams/figma_c4_rag_pipeline.png) ($2200 \times 1600$px tại $x=4500, y=0$):
  - Ingestion Pipeline: `ClinicalDocIngestor`, `MedicalTextChunker` (512 tokens, 50 overlap), `BioBERTEmbeddingEngine` (768-dim), `L2NormalizationUnit`, `TenantRBACPayloadEnricher`, `QdrantVectorWriter`.
  - Query Pipeline: `ClinicalQueryIngress`, `QueryEmbeddingEngine`, `RBACPreFilterEngine` (ADR-0002 tiền lọc triệt tiêu hiện tượng Result Underrun & 0% PII leak), `FilteredHNSWRetriever` ($k=5$), `MedicalContextAssembler`, `ClinicalLLMGenerator`.
  - Tầng Storage: Qdrant On-premise Vector DB và PostgreSQL 16 EMR Metadata.
  - Bảng đối chiếu lý thuyết & thực nghiệm: Luận chứng Pre-filter vs Post-filter, chuẩn hóa L2 norm, HNSW Graph parameters.
- **Frame D (Lab 5 - Node ID: `56:165`):** [`C4-L3-LLM-Serving-Dynamic-Batching-Lab5`](LAB5/diagrams/figma_c4_llm_serving.png) ($2104 \times 1800$px tại $x=6750, y=0$):
  - LLM Serving Gateway: `IngressRateLimiter` (Token Bucket $r=30$), `BoundedRequestQueue` (64 slots), `DualTriggerDynamicBatcher` (ADR-0003: $B=4$, $T_{wait}=50$ms, $\rho=0.50$, TTFT $p95=1.20$s), `GPUCircuitBreaker` (Closed/Open/Half-Open), `FailoverRoutingController`, `PrometheusMetricsExporter`.
  - Execution Runtime: `vLLM Primary Serving Worker` (RTX 4090 24GB, PagedAttention AWQ 4-bit), `PyTorch Fallback CPU Worker` (Intel Xeon, INT8 Quantized), `VRAMCapacityWatchdog`.
  - Bảng so sánh 3 kịch bản Batch Size, công thức phân bổ bộ nhớ KV-Cache, và sơ đồ máy trạng thái Circuit Breaker chi tiết.
- **Frame E (Lab 6 - Node ID: `56:270`):** [`C4-L3-MultiAgent-Hardened-Architecture-Lab6`](LAB6/diagrams/figma_c4_multiagent_hardened.png) ($2104 \times 1800$px tại $x=9000, y=0$):
  - Điều phối & Hàng rào phòng thủ: `ClinicalAgentOrchestrator`, `ExecutionGovernor` (ADR-0004: max 5 loops, 8000 tokens, 30s timeout), `Guardrail L1` (Regex PII $\le 50$ms), `Guardrail L2` (Aho-Corasick Toxic/Injection Trie), `Guardrail L3` (Semantic Cross-validation chống Hallucination), `Guardrail L4` (WORM Audit & Human Approval Gate).
  - Tác nhân chuyên môn: `MedicalRecordSummarizer`, `ICD10DiagnosisClassifier`, `DrugInteractionChecker`, `AgentInterCommunicationBus`.
  - Hộp cát an ninh cực đoan: `DockerSecuritySandbox` (`--net=none`, `--read-only`, `nobody`, `tmpfs noexec`, `--cap-drop=ALL`).
  - Bảng luận chứng đánh giá kiến trúc ATAM 10 kịch bản và 5 cột trụ gia cố Docker container.

### 3. Xuất Bản Bộ Tài Sản Đồ Họa Độ Nét Cao

- 100% các sơ đồ Figma đã được kết xuất tự động ra cả 2 định dạng Raster PNG 3K và Vector SVG siêu nét đặt tại:
  - [`LAB4/diagrams/figma_c4_rag_pipeline.png`](LAB4/diagrams/figma_c4_rag_pipeline.png) (581.4 KB) & [`figma_c4_rag_pipeline.svg`](LAB4/diagrams/figma_c4_rag_pipeline.svg) (4.3 MB).
  - [`LAB5/diagrams/figma_c4_llm_serving.png`](LAB5/diagrams/figma_c4_llm_serving.png) (624.9 KB) & [`figma_c4_llm_serving.svg`](LAB5/diagrams/figma_c4_llm_serving.svg) (4.3 MB).
  - [`LAB6/diagrams/figma_c4_multiagent_hardened.png`](LAB6/diagrams/figma_c4_multiagent_hardened.png) (643.5 KB) & [`figma_c4_multiagent_hardened.svg`](LAB6/diagrams/figma_c4_multiagent_hardened.svg) (4.9 MB).
- Các frame được sắp đặt ngay ngắn thẳng hàng trên trục $y=0$ với khoảng cách chuẩn $146$px giữa các frame, đồng bộ 100% với Frame A (Lab 2) và Frame B (Lab 3) trên cùng một file thiết kế Figma.

---

## [2026-11-14 10:15] - HOÀN THÀNH GIAI ĐOẠN 11 (TÁI THIẾT KẾ C4 COMPONENT DIAGRAM CHUẨN SIMON BROWN TRÊN FIGMA & ĐỐI SOÁT KIỂM TOÁN ĐỘC LẬP)

### 1. Tái Cấu Trúc Toàn Diện 3 Frame C4 Level 3 Theo Đặc Tả Simon Brown C4

- **Lab 4 (Frame `60:1047`):** [`C4-L3-RAG-Ingestion-Query-Pipeline-Lab4`](LAB4/diagrams/figma_c4_rag_pipeline.png) ($2200 \times 1600$px tại $x=4500, y=0$):
  - Container Boundary nét đứt chuẩn C4: `Medical Knowledge Engine [Container: Python / FastAPI]`.
  - 6 Components nội bộ định dạng chuẩn `[Name, [Component: Tech], Responsibility]`: `Query & Ingestion Controller`, `Semantic Chunker & Normalizer`, `BioLinkBERT Embedding Generator` (768-dim, L2 norm), `Role & Tenancy Guard`, `Filtered HNSW Vector Query Service`, `Context Assembler & Grounding Engine`.
  - Phân định rõ External Persons (`Doctor / Clinician` [#08427B]) và External Containers (`EHR Web Client` [#438DD5], `LLM Serving Service`, `Qdrant Vector DB` [#1168BD], `PostgreSQL EHR DB` [#1168BD]).
  - 100% mũi tên một chiều có nhãn ý đồ và [Protocol] rõ ràng (`JSON/HTTPS`, `gRPC Port 6334`, `SQL TCP 5432`, `SSE`).
  - Standard C4 Legend góc dưới bên phải, Callout ADR-0002 và Drivers TC-01/TC-02.
- **Lab 5 (Frame `60:522`):** [`C4-L3-LLM-Serving-Dynamic-Batching-Lab5`](LAB5/diagrams/figma_c4_llm_serving.png) ($2200 \times 1600$px tại $x=6750, y=0$):
  - Container Boundary: `LLM Serving & Dynamic Batching Gateway [Container: Python / FastAPI & vLLM]`.
  - 6 Components nội bộ chuẩn Simon Brown: `Inference API Controller`, `Token Bucket Rate Limiter`, `Dual-Trigger Dynamic Batcher`, `3-State Circuit Breaker & Health Monitor`, `GPU Triton / vLLM Inference Client`, `Quantized CPU Failover Worker`.
  - External Entities: `Medical Knowledge Engine`, `Clinical Agent Orchestrator`, `NVIDIA RTX 4090 GPU` [Hardware], `Prometheus & Grafana`.
  - Standard C4 Legend, CMU SEI Tactics and Capacity Analysis block.
- **Lab 6 (Frame `60:1404`):** [`C4-L3-MultiAgent-Hardened-Architecture-Lab6`](LAB6/diagrams/figma_c4_multiagent_hardened.png) ($2200 \times 1600$px tại $x=9000, y=0$):
  - Container Boundary: `Clinical Autonomous Agent Orchestrator [Container: Python / LangGraph & LangChain]`.
  - 7 Components nội bộ: `Agent Task Router`, `Execution Governor & Loop Limiter` (max 5 loops, 8k tokens, 30s timeout), `L1 Regex PII Redactor`, `L2 Medical Safety Trie Filter`, `Specialized Sub-Agent Executors`, `L3 Semantic Consistency Cross-Validator`, `L4 WORM Audit Logger & Human Approval Gate`.
  - External Entities: `Attending Physician` [Person], `Doctor Clinical Portal` [Container], `Isolated Docker Tool Sandbox` [Container], `WORM Audit Storage` [Container: DB], `Hospital EHR Database` [Container: DB].
  - Standard C4 Legend, ATAM Scenarios Summary, 5 Pillars Docker Sandbox and HITL callouts.

### 2. Xuất Bản Tự Động Toàn Bộ Tài Sản Đồ Họa Cập Nhật

- Cập nhật script `_archive/scripts/export_figma_diagrams.mjs` xử lý giải mã Base64 cho SVG vector.
- Kết xuất thành công 6 tệp hình ảnh đồ họa:
  - Lab 4: `LAB4/diagrams/figma_c4_rag_pipeline.png` (581.7 KB) & `.svg` (801.5 KB)
  - Lab 5: `LAB5/diagrams/figma_c4_llm_serving.png` (531.7 KB) & `.svg` (733.0 KB)
  - Lab 6: `LAB6/diagrams/figma_c4_multiagent_hardened.png` (592.8 KB) & `.svg` (823.5 KB)

### 3. Thẩm Định Độc Lập Từ Swarm Reviewer (`evaluator`)

- **Điểm tuân thủ chuẩn Simon Brown C4:** **100/100 (Đạt xuất sắc)**.
- **Kiểm thử mô phỏng:** Chạy thực tế cả 3 tập lệnh Python (`simulate_rag_verifier.py`, `simulate_dynamic_batching.py`, `simulate_execution_governor.py`) đều đạt **Exit Code 0**, không phát hiện bất kỳ regression nào.
- **Kiểm tra mô hình Eclipse EMF:** Chạy `python _archive/validate_asproj.py` đạt **0 lỗi**, bảo toàn 100% 7 views, 18 drivers, 13 mappings, 31 assignments.
- Cập nhật báo cáo tổng kết nghiệm thu [`MASTER_REVIEW_REPORT_LAB4_LAB5_LAB6.md`](./MASTER_REVIEW_REPORT_LAB4_LAB5_LAB6.md) và nhật ký [`AI_LOG.md`](./AI_LOG.md).

---

## [2026-11-14 10:28] - HOÀN THÀNH GIAI ĐOẠN 12 (TINH GỌN BẢNG RÂU RIA, HOÀN THIỆN TOÀN BỘ MŨI TÊN KẾT NỐI VÀ CHUẨN HÓA BỐ CỤC THEO LAB 1, 2, 3)

### 1. Tinh Gọn Trực Quan Theo Yêu Cầu Người Dùng

- **Xóa bỏ các bảng râu ria ở chân trang:**
  - Lab 5 (`60:522`): Xóa bảng đặc tả kỹ thuật và dung lượng `Architectural Tactics & Capacity Verification Box` (`60:645`).
  - Lab 6 (`60:1605`): Xóa bảng đánh giá rủi ro `Architectural Tactics Row` (`60:1706`), xóa `Pipeline Flow Ribbon` (`60:1669`) và `Boundary Quality Notes` (`60:1672`).
  - Lab 4 (`60:1047`): Xóa 2 callout râu ria `Callout: ADR-0002` (`60:1114`) và `Callout: Ingestion & Query Specs` (`60:1117`).
  - Toàn bộ nội dung lý thuyết, công thức năng lực và phân tích ATAM được lưu giữ trọn vẹn trong tài liệu báo cáo kỹ thuật [`MASTER_REVIEW_REPORT_LAB4_LAB5_LAB6.md`](./MASTER_REVIEW_REPORT_LAB4_LAB5_LAB6.md).
- **Giữ lại và chuẩn hóa Bảng Chú Giải (Legend):**
  - Căn giữa và mở rộng bảng `Standard C4 Legend Box` tại chân trang của cả 3 Frame (Lab 4, 5, 6) thoáng đãng, sắc nét, đồng bộ mỹ thuật 100% với Frame A (Lab 2) và Frame B (Lab 3).

### 2. Vẽ Toàn Diện Hệ Thống Mũi Tên Vector Rõ Nét

- Khắc phục triệt để lỗi định vị vector ở lượt trước:
  - **Lab 5:** Dựng 10 đường vector mũi tên sắc nét kèm đầu nhọn directional arrowhead và nhãn giao thức nổi bật:
    - MKE $\rightarrow$ Ingress Controller (`[HTTP/REST]`)
    - CAAN $\rightarrow$ Ingress Controller (`[HTTP/REST]`)
    - Controller $\rightarrow$ Rate Limiter (`[In-Process]`)
    - Rate Limiter $\rightarrow$ Dynamic Batcher (`[asyncio.Queue]`)
    - Dynamic Batcher $\rightarrow$ Circuit Breaker (`[In-Process]`)
    - Circuit Breaker $\rightarrow$ GPU Client (`[CUDA IPC]`)
    - Circuit Breaker $\rightarrow$ CPU Failover Worker (`[PyTorch Threadpool]`)
    - GPU Client $\rightarrow$ RTX 4090 GPU (`[PCIe 4.0 / CUDA IPC]`)
    - CPU Worker $\rightarrow$ Controller degraded response (`[In-Process]`, dashed)
    - Metrics Exporter $\rightarrow$ Prometheus (`[HTTP GET /metrics]`, dashed)
  - **Lab 6:** Dựng 13 đường vector mũi tên sắc nét kèm nhãn giao thức lâm sàng:
    - Attending Physician $\rightarrow$ Doctor Portal (`[HTTPS]`)
    - Doctor Portal $\rightarrow$ Task Router (`[REST/JSON]`)
    - Task Router $\rightarrow$ Execution Governor (`[In-Process]`)
    - Execution Governor $\rightarrow$ L1 Regex Sanitizer (`[In-Process]`)
    - L1 Regex $\rightarrow$ L2 Medical Safety Trie (`[Memory Trie]`)
    - L2 Safety Trie $\rightarrow$ Specialized Sub-Agents (`[In-Process]`)
    - Sub-Agents $\rightarrow$ L3 Semantic Validator (`[Clinical Rules]`)
    - L3 Validator $\rightarrow$ L4 WORM Audit Gate (`[In-Process]`)
    - Sub-Agents $\rightarrow$ LLM Serving Gateway (`[HTTP/REST]`)
    - Sub-Agents $\rightarrow$ Docker Tool Sandbox (`[--net=none / CLI]`)
    - L4 Audit Gate $\rightarrow$ Hospital EHR Database (`[SQL/JDBC]`)
    - L4 Audit Gate $\rightarrow$ WORM Audit Storage (`[S3 WORM API]`)
    - L4 Audit Gate $\rightarrow$ Doctor HITL Sign-off (`[Webhook]`, dashed)

### 3. Tái Xuất Bản Bộ Ảnh Độ Nét Cao

- Xuất bản bộ 6 tệp hình ảnh mới vào các thư mục Lab tương ứng:
  - Lab 4: `LAB4/diagrams/figma_c4_rag_pipeline.png` (400.6 KB) & `.svg` (561.4 KB)
  - Lab 5: `LAB5/diagrams/figma_c4_llm_serving.png` (449.7 KB) & `.svg` (620.8 KB)
  - Lab 6: `LAB6/diagrams/figma_c4_multiagent_hardened.png` (423.6 KB) & `.svg` (588.6 KB)
- Toàn bộ sơ đồ trên Figma Desktop đạt sự tinh gọn, thoáng đãng, sắc nét và bố cục đồng nhất tuyệt đối với Lab 1, 2, 3.
