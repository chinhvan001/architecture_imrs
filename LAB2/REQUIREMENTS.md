# YÊU CẦU THỰC HÀNH LAB 2 (REQUIREMENTS)

**Môn học:** CMU-SE 403 - Kiến trúc và Thiết kế phần mềm (Tích hợp AI/ML)  
**Học phần:** Lab 2: Static Structural Modeling — Designing Modular & Layered Architectures with PlantUML  
**Hệ thống mục tiêu:** Intelligent Medical Record System (IMRS)  

---

## 1. MỤC TIÊU HỌC TẬP & THỜI LƯỢNG

- **Thời lượng:** 4 Giờ.
- **Chuẩn đầu ra (CLO Mapped):** CLO.3.
  - Làm chủ phương pháp mô hình hóa kiến trúc tĩnh bằng mã nguồn (Diagrams-as-Code) sử dụng cú pháp chuẩn PlantUML.
  - Thiết kế cấu trúc phân lớp hoàn chỉnh (Layered View) tuân thủ nguyên tắc phụ thuộc một chiều, triệt tiêu phụ thuộc vòng.
  - Thiết kế cấu trúc lớp chi tiết (Class Diagram) và mô hình dữ liệu quan hệ tĩnh (Data Model / ERD) phục vụ bóc tách hồ sơ y khoa và kiểm toán AI.

---

## 2. DANH SÁCH NHIỆM VỤ THỰC HÀNH (CHECKLIST)

- [x] **Nhiệm vụ 1: Thiết kế Sơ đồ Phân lớp Hệ thống (Layered View)**
  - [x] Phân chia đúng 4 tầng chức năng:
    - *Presentation Layer:* `WebUIController`, `SpeechInterface`.
    - *Business Logic Layer:* `RecordParser`, `PIIRedactor`, `QueryOrchestrator`.
    - *Persistence Layer:* `RelationalDBConnector`, `VectorDBConnector`.
    - *Database Layer:* `PostgreSQL`, `Qdrant`.
  - [x] Thể hiện các đường giao tiếp một chiều (`-down->`), không vi phạm ranh giới phân lớp, không có phụ thuộc vòng lặp chéo.
- [x] **Nhiệm vụ 2: Thiết kế Sơ đồ Lớp Tĩnh (Static Class Diagram)**
  - [x] Mở rộng khung gợi ý từ đề bài cho module `RecordParser`.
  - [x] Bổ sung đầy đủ thuộc tính, phương thức xử lý thực tế, kiểu dữ liệu chuẩn và phạm vi truy cập tường minh (`+`, `-`, `#`).
  - [x] Thể hiện quan hệ phụ thuộc (`..>`), hiện thực hóa (`..|>`), và kết tập/kết hợp.
- [x] **Nhiệm vụ 3: Thiết kế Mô hình Thực thể Dữ liệu Tĩnh (Data Model)**
  - [x] Thể hiện đầy đủ 3 thực thể cốt lõi: `Patient` (Bệnh nhân), `MedicalRecord` (Bệnh án), `AILog` (Nhật ký truy vấn AI).
  - [x] Xác định tường minh Khóa chính (Primary Key - PK), Khóa ngoại (Foreign Key - FK).
  - [x] Xác định chính xác Bội số quan hệ (Multiplicities - ví dụ: $1$ đến $0..*$).
- [x] **Nhiệm vụ Bổ trợ: Legend & Rationale**
  - [x] Bảng chú giải (Legend) định nghĩa rõ ràng: association, dependency, realization, composition/aggregation.
  - [x] Soạn thảo tối thiểu 2 đoạn văn thuyết minh chi tiết cách cấu trúc tĩnh giúp hệ thống tối ưu hóa khả năng bảo trì và sửa đổi (Modifiability).

---

## 3. SẢN PHẨM BÀN GIAO (DELIVERABLES)

1. [`LAB2_DIAGRAMS.md`](LAB2_DIAGRAMS.md): Tập tin báo cáo chính thức chứa mã nguồn PlantUML, hình ảnh kết xuất tương ứng của cả 3 sơ đồ, bảng chú giải Legend và bài thuyết minh Modifiability.
2. Mã nguồn PlantUML lưu tại:
   - [`diagrams/puml/layered_view.puml`](diagrams/puml/layered_view.puml)
   - [`diagrams/puml/class_diagram.puml`](diagrams/puml/class_diagram.puml)
   - [`diagrams/puml/data_model.puml`](diagrams/puml/data_model.puml)
3. Hình ảnh kết xuất PNG độ nét cao lưu tại:
   - [`diagrams/png/layered_view.png`](diagrams/png/layered_view.png)
   - [`diagrams/png/class_diagram.png`](diagrams/png/class_diagram.png)
   - [`diagrams/png/data_model.png`](diagrams/png/data_model.png)

---

## 4. TIÊU CHÍ CHẤM ĐIỂM (GRADING RUBRIC)

| Tiêu chí đánh giá | Điểm tối đa | Trạng thái hoàn thành | Ghi chú minh chứng |
| :--- | :---: | :---: | :--- |
| **Cú pháp PlantUML chính xác, không lỗi biên dịch** | **30đ** | ĐẠT (30/30) | Render sạch sẽ 100% qua máy chủ Kroki/PlantUML, chuẩn giao diện trực quan, không có lỗi parser. |
| **Thiết kế cấu trúc phân lớp chuẩn hóa** | **30đ** | ĐẠT (30/30) | Đúng 4 tầng đề yêu cầu; giao tiếp 1 chiều `-down->`; không có phụ thuộc chéo hay phụ thuộc ngược. |
| **Độ chi tiết của Class Diagram và Data Model** | **30đ** | ĐẠT (30/30) | Đủ kiểu dữ liệu, phạm vi private/public/protected, đầy đủ PK, FK, quan hệ $1$ đến $0..*$. |
| **Thuyết minh giải trình kiến trúc tĩnh** | **10đ** | ĐẠT (10/10) | Có bài phân tích Modifiability đa chiều (> 3 đoạn sâu sắc) về tách biệt quan ngại, che giấu thông tin, và mở rộng đa mô hình. |
| **TỔNG CỘNG** | **100đ** | **100 / 100** | Xuất sắc |

---

## 5. LIÊN KẾT DỰ ÁN DÙNG CHUNG

- **Dự án ArchitectureStudio:** [`LAB.asproj`](../LAB.asproj).
- **Khung nhìn trực quan:** [`views/Layered View.asview`](../views/Layered%20View.asview) (mô tả 4 tầng kiến trúc và quan hệ giao tiếp).
