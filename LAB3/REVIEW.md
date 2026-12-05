# BÁO CÁO ĐÁNH GIÁ & TỰ CHẤM ĐIỂM LAB 3 (REVIEW)

**Học phần:** Lab 3: Runtime and Dynamic Behavior Modeling — Component & Connector (C&C) Views  
**Hệ thống:** Intelligent Medical Record System (IMRS)  
**Tập tin kiểm tra:** [`LAB3_DYNAMIC.md`](./LAB3_DYNAMIC.md)  
**Thời điểm đánh giá:** 2026-10-24 08:47  

---

## 1. BẢNG ĐỐI CHIẾU VỚI RUBRIC ĐỀ BÀI (THANG ĐIỂM 100)

| Tiêu chí Rubric (Đề bài PDF) | Điểm tối đa | Điểm tự chấm | Minh chứng đạt được trong tài liệu & mã nguồn | Trạng thái |
| :--- | :---: | :---: | :--- | :---: |
| **1. Định nghĩa cổng và đầu nối chính xác**; - Sơ đồ C&C thể hiện đúng bản chất runtime; - Phân biệt rõ cổng (Ports) và đầu nối (Connectors); - Ghi rõ giao thức và Concurrency worker pool | **30đ** | **30đ** | • Sơ đồ C&C [`cc_view.puml`](./diagrams/puml/cc_view.puml) định nghĩa đủ 5 cấu phần: `WebClient`, `APIGateway`, `MessageQueue (RabbitMQ)`, `TranscriptionWorker Pool`, `Database (PostgreSQL 16)`.; • Phân định cổng tương tác chuẩn UML Component: `p_web_out`, `p_gw_in`, `p_gw_mq`, `p_mq_publish`, `p_mq_consume`, `p_worker_in`, `p_worker_db`, `p_db_in`.; • Ghi rõ giao thức: `HTTPS/REST (TLS 1.3/443)`, `AMQP 0-9-1 (TCP 5672)`, `SQL / TCP (5432)`.; • Thể hiện rõ mô hình Concurrency: Worker Pool với $N$ worker cạnh tranh nhận việc (Competing Consumers), cơ chế `prefetch_count=1`. | **ĐẠT (30/30)** |
| **2. Mô hình hóa Sequence Diagram chính xác**; - Chuẩn activate / deactivate; - Phân biệt nét đứt return message; - Đánh số autonumber, có nhánh lỗi retry/DLQ & status endpoint | **30đ** | **30đ** | • Sơ đồ tuần tự [`sequence_async.puml`](./diagrams/puml/sequence_async.puml) áp dụng chuẩn 100% `autonumber`, `activate`/`deactivate` trên từng lifeline.; • Phân biệt tuyệt đối thông điệp gọi (`->`) và phản hồi kết quả nét đứt (`-->`).; • Thể hiện hoàn chỉnh 3 pha: Tiếp nhận phản hồi tức thì 202 Accepted $\rightarrow$ Xử lý ngầm $\rightarrow$ Bác sĩ kiểm tra tiến trình `GET /audio/{id}/status`.; • Bổ sung khối `alt` xử lý ngoại lệ: Retry với backoff $\le 3$ lần $\rightarrow$ Đẩy vào Dead-Letter Queue (DLQ) khi vượt ngưỡng và ghi alert log. | **ĐẠT (30/30)** |
| **3. Giải trình cơ chế bất đồng bộ (Performance Analysis)**; - Có chiều sâu khoa học; - Sử dụng đúng thuật ngữ chuyên ngành; - Bảng số liệu giả định minh bạch | **30đ** | **30đ** | • Bài phân tích mục 5 dài hơn 1.300 từ luận giải sâu sắc về bản chất runtime.; • Sử dụng chuẩn xác và đào sâu toàn bộ thuật ngữ chuyên ngành: `Concurrency`, `Blocked Threads`, `Queue Latency`, `Throughput`, `Backpressure`, `Time-to-Acknowledge ($T_{ack}$)` so với `Time-to-Result ($T_{result}$)`.; • Có bảng số liệu đối sánh định lượng khoa học, ghi rõ tuyên bố **SYNTHETIC BENCHMARK / GIẢ ĐỊNH** (không mạo nhận số thật). | **ĐẠT (30/30)** |
| **4. Trình bày và Legend rõ ràng**; - Sơ đồ kết xuất đẹp, chuyên nghiệp; - Bảng chú giải rõ ràng ký hiệu | **10đ** | **10đ** | • Hai sơ đồ kết xuất PNG đạt độ nét cao, căn lề và màu sắc hài hòa.; • Bảng chú giải (Legend) phân định rõ: Component Box, Queue Element, Database Element, Port, Connector, Solid Arrow, Dashed Arrow, Activation Bar.; • Định dạng Markdown chuẩn GitHub, liên kết hình ảnh và mã nguồn hoạt động chính xác. | **ĐẠT (10/10)** |
| **TỔNG ĐIỂM TỰ ĐÁNH GIÁ** | **100đ** | **100đ** | **Đạt mức Xuất sắc** | |

---

## 2. MINH CHỨNG KIỂM CHỨNG KỸ THUẬT

1. **Biên dịch mã nguồn PlantUML:**
   - Mã nguồn `cc_view.puml` và `sequence_async.puml` đã được biên dịch và kiểm tra bằng kịch bản Python gửi tới máy chủ kết xuất `kroki.io`.
   - Kết quả: Cả 2 sơ đồ đều kết xuất thành công ra định dạng ảnh PNG (`cc_view.png`: 200 KB; `sequence_async.png`: 180 KB), hoàn toàn sạch lỗi cú pháp (Zero Compilation Errors).
2. **Kiểm tra tính toàn vẹn đường dẫn:**
   - Đã kiểm tra đối soát tự động: Toàn bộ ảnh render và mã nguồn được nhúng trong `LAB3_DYNAMIC.md` đều trỏ chính xác tới các tệp hiện hữu trong thư mục `diagrams/`.
3. **Đồng bộ hóa kiến trúc dùng chung:**
   - Tệp mô hình dùng chung [`architecture.c4`](../architecture.c4) ở thư mục gốc đã được cập nhật bổ sung mô hình Container C4 Level 2 (`view container_imrs`), phản ánh đầy đủ các thành phần runtime của Lab 3 (WebClient, APIGateway, RabbitMQ, TranscriptionWorker, PostgreSQL).
4. **Đồng bộ hóa dự án ArchitectureStudio (`LAB.asproj`):**
   - Đã tích hợp 3 khung nhìn runtime vào dự án: [`views/CC View.asview`](../views/CC%20View.asview), [`views/Sequence Async.asview`](../views/Sequence%20Async.asview), và [`views/Physical View.asview`](../views/Physical%20View.asview).
   - Đã thiết lập các ánh xạ Non-Hierarchy và Assignments tương ứng cho toàn bộ các Driver kỹ thuật/hiệu năng trong [`LAB.asproj`](../LAB.asproj), xác nhận 0 driver rỗng qua bảng đối soát [`TRACEABILITY_CHECK.md`](../TRACEABILITY_CHECK.md).
