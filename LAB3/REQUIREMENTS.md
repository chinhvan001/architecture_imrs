# YÊU CẦU THỰC HÀNH LAB 3 (REQUIREMENTS)

**Môn học:** CMU-SE 403 - Kiến trúc và Thiết kế phần mềm (Tích hợp AI/ML)  
**Học phần:** Lab 3: Runtime and Dynamic Behavior Modeling — Component & Connector (C&C) Views  
**Hệ thống mục tiêu:** Intelligent Medical Record System (IMRS)  

---

## 1. MỤC TIÊU HỌC TẬP & THỜI LƯỢNG

- **Thời lượng:** 4 Giờ.
- **Chuẩn đầu ra (CLO Mapped):** CLO.3.
  - Làm chủ tư duy và kỹ năng mô hình hóa kiến trúc động (Dynamic & Runtime Behavior).
  - Thiết kế sơ đồ Cấu phần & Đầu nối (Component & Connector - C&C View) mô tả cơ chế thực thi thời gian thực, cơ chế gắn kết (attachment), đồng thời (concurrency) và xử lý bất đồng bộ qua Message Broker.
  - Xây dựng sơ đồ tuần tự (Sequence Diagram) chuẩn hóa thể hiện đầy đủ luồng xử lý bất đồng bộ tải âm thanh y tế, giải mã Whisper STT, cơ chế retry/dead-letter queue và truy vấn trạng thái.
  - Phân tích và đánh giá khoa học về độ trễ runtime (Performance & Latency Analysis) giữa kiến trúc REST đồng bộ và hàng đợi bất đồng bộ.

---

## 2. DANH SÁCH NHIỆM VỤ THỰC HÀNH (CHECKLIST)

- [x] **Nhiệm vụ 1: Thiết kế Sơ đồ Cấu phần & Đầu nối (C&C View)**
  - [x] Khởi tạo sơ đồ PlantUML Component Diagram mô tả trạng thái Runtime.
  - [x] Thể hiện đủ 5 Components: `WebClient` (Browser), `APIGateway` (Reverse Proxy), `MessageQueue` (RabbitMQ), `TranscriptionWorker` (Python service - mô hình Whisper), `Database` (PostgreSQL).
  - [x] Phân biệt tường minh Cổng giao tiếp (**Ports**) và Đầu nối (**Connectors**).
  - [x] Ghi rõ giao thức truyền thông tại các cổng bằng text-annotation (ví dụ: `HTTPS / REST`, `AMQP 0-9-1`, `SQL / TCP`).
  - [x] Thể hiện tính đồng thời (**Concurrency**): nhiều worker instances cùng lắng nghe và tiêu thụ thông điệp từ hàng đợi.
- [x] **Nhiệm vụ 2: Thiết kế Sơ đồ Tuần tự Bất đồng bộ (Sequence Diagram)**
  - [x] Áp dụng đúng các từ khóa `activate`, `deactivate`, phân biệt rõ nét liền (call) và nét đứt (return messages), đánh số tự động `autonumber`.
  - [x] Hoàn thiện kịch bản: Bác sĩ gửi file âm thanh $\rightarrow$ API Gateway publish event $\rightarrow$ Gateway trả `202 Accepted (Processing)` ngay lập tức.
  - [x] Worker chạy ngầm dequeue task $\rightarrow$ chạy Whisper STT $\rightarrow$ lưu kết quả vào Database.
  - [x] Bổ sung nhánh xử lý ngoại lệ và khả năng phục hồi lỗi: Worker crash/lỗi $\rightarrow$ Retry và Dead-Letter Queue (DLQ).
  - [x] Bổ sung cơ chế tra cứu trạng thái tiến trình xử lý âm thanh: Endpoint `GET /audio/{id}/status`.
- [x] **Nhiệm vụ 3: Bản Phân tích Hiệu năng Thời gian thực (Performance Analysis)**
  - [x] Soạn thảo bài phân tích chuyên sâu (~1 trang) đối sánh giữa REST đồng bộ và Hàng đợi bất đồng bộ đối với trải nghiệm và Response time của bác sĩ.
  - [x] Sử dụng chuẩn xác các khái niệm kỹ thuật: `Concurrency`, `Blocked Threads`, `Queue Latency`, `Throughput`, `Backpressure`, `Time-to-acknowledge` so với `Time-to-result`.
  - [x] Dẫn chứng bảng số liệu so sánh định lượng (ghi rõ là số liệu GIẢ ĐỊNH / SYNTHETIC).
- [x] **Nhiệm vụ Bổ trợ: Legend & Rút tỉa Kiến trúc**
  - [x] Bảng chú giải (Legend) phân định rõ: Port, Connector, Component, Thông điệp đồng bộ/bất đồng bộ.
  - [x] Kết xuất ảnh PNG độ phân giải cao và chèn vào tài liệu `LAB3_DYNAMIC.md`.

---

## 3. SẢN PHẨM BÀN GIAO (DELIVERABLES)

1. [`LAB3_DYNAMIC.md`](LAB3_DYNAMIC.md): Tài liệu báo cáo chính thức hoàn chỉnh gồm sơ đồ C&C, Sequence Diagram, bảng Legend và bài phân tích Performance Analysis.
2. Mã nguồn PlantUML:
   - [`diagrams/puml/cc_view.puml`](diagrams/puml/cc_view.puml)
   - [`diagrams/puml/sequence_async.puml`](diagrams/puml/sequence_async.puml)
3. Hình ảnh kết xuất PNG:
   - [`diagrams/png/cc_view.png`](diagrams/png/cc_view.png)
   - [`diagrams/png/sequence_async.png`](diagrams/png/sequence_async.png)

---

## 4. TIÊU CHÍ CHẤM ĐIỂM (GRADING RUBRIC)

| Tiêu chí đánh giá | Điểm tối đa | Trạng thái dự kiến | Ghi chú minh chứng |
| :--- | :---: | :---: | :--- |
| **Định nghĩa cổng và đầu nối chính xác** | **30đ** | 30 / 30 | Thể hiện đúng bản chất runtime C&C, phân biệt rõ Port và Connector, ghi rõ giao thức và Concurrency worker pool. |
| **Mô hình hóa Sequence Diagram chính xác** | **30đ** | 30 / 30 | Chuẩn cú pháp `activate`/`deactivate`, nét đứt phản hồi, có nhánh lỗi retry/DLQ và endpoint kiểm tra trạng thái. |
| **Giải trình cơ chế bất đồng bộ (Performance Analysis)** | **30đ** | 30 / 30 | Phân tích sâu sắc, dùng đúng thuật ngữ chuyên ngành (Blocked Threads, Backpressure, Time-to-acknowledge), có bảng đối chiếu giả định. |
| **Trình bày và Legend rõ ràng** | **10đ** | 10 / 10 | Bảng chú giải đầy đủ ký hiệu C&C và Sequence; định dạng Markdown chuyên nghiệp. |
| **TỔNG CỘNG** | **100đ** | **100 / 100** | Xuất sắc |

---

## 5. LIÊN KẾT DỰ ÁN DÙNG CHUNG

- **Dự án ArchitectureStudio:** [`LAB.asproj`](../LAB.asproj).
- **Mô hình C4 cấp cao:** [`architecture.c4`](../architecture.c4).
