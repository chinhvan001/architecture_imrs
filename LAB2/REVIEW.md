# BÁO CÁO ĐÁNH GIÁ & TỰ CHẤM ĐIỂM LAB 2 (REVIEW)

**Học phần:** Lab 2: Static Structural Modeling — Designing Modular & Layered Architectures with PlantUML  
**Hệ thống:** Intelligent Medical Record System (IMRS)  
**Tập tin kiểm tra:** [`LAB2_DIAGRAMS.md`](./LAB2_DIAGRAMS.md)  
**Thời điểm đánh giá:** 2026-10-24 08:44  

---

## 1. BẢNG ĐỐI CHIẾU VỚI RUBRIC ĐỀ BÀI (THANG ĐIỂM 100)

| Tiêu chí Rubric (Đề bài PDF) | Điểm tối đa | Điểm ước lượng | Lỗi / Thiếu sót phát hiện | Cách khắc phục / Đã sửa | Trạng thái |
| :--- | :---: | :---: | :--- | :--- | :---: |
| **1. Cú pháp PlantUML chính xác, không lỗi biên dịch**; - Bản vẽ hiển thị sạch sẽ, không lỗi cú pháp | **30đ** | **30đ** | Không có lỗi. Đã kiểm thử render thực tế cả 3 file `.puml` (`layered_view.puml`, `class_diagram.puml`, `data_model.puml`) qua HTTP API Kroki: kết xuất thành công 100% ra PNG sắc nét, 0 lỗi cú pháp. | Tiếp tục duy trì mã nguồn chuẩn hóa. | **ĐẠT (30/30)** |
| **2. Thiết kế cấu trúc phân lớp chuẩn hóa**; - Đúng 4 lớp, đúng component đề yêu cầu, 1 chiều `-down->`, không vòng lặp chéo | **30đ** | **30đ** | Không có lỗi. Bản vẽ phân chia chuẩn xác 4 tầng:; - Presentation: `WebUIController`, `SpeechInterface`; - Business Logic: `RecordParser`, `PIIRedactor`, `QueryOrchestrator`; - Persistence: `RelationalDBConnector`, `VectorDBConnector`; - Database: `PostgreSQL`, `Qdrant`; Tất cả mũi tên liên tầng đều là `-down->` nghiêm ngặt, nội tầng dùng `..>`, không có bất kỳ phụ thuộc vòng nào. | Bản vẽ đã tinh chỉnh tối ưu: loại bỏ nhãn Closed Layer theo yêu cầu, component ôm sát tên gọi, tên căn giữa, mũi tên kéo dài hiển thị trọn vẹn nhãn kỹ thuật, 4 tầng thẳng hàng cạnh trái - phải tuyệt đối. | **ĐẠT (30/30)** |
| **3. Độ chi tiết của Class Diagram và Data Model**; - Đầy đủ kiểu dữ liệu, phạm vi truy cập (private/public), bội số quan hệ | **30đ** | **30đ** | Rất chi tiết và vượt yêu cầu:; - Class Diagram: Bổ sung 3 enum, interface `INERExtractor`, lớp hiện thực `LocalBERTExtractor`, đầy đủ kiểu dữ liệu, phạm vi `+`, `-`, `#`.; - Data Model: 5 thực thể (`Patient`, `Doctor`, `MedicalRecord`, `MedicalEntity`, `AILog`), đủ PK (`<<PK>>`), FK (`<<FK>>`), kiểu dữ liệu SQL chuẩn, bội số Crow's Foot `\|\|--o{` ($1$ đến $0..*$). | Giữ nguyên cấu trúc dữ liệu chặt chẽ và chuẩn y khoa. | **ĐẠT (30/30)** |
| **4. Thuyết minh giải trình kiến trúc tĩnh**; - Viết ít nhất 2 đoạn văn thuyết minh cách cấu trúc tĩnh giúp hệ thống dễ bảo trì (Modifiability) | **10đ** | **10đ** | Đề bài yêu cầu $\ge 2$ đoạn, tài liệu hiện có **4 đoạn văn chuyên sâu** (~1.200 từ) luận giải đa chiều về Modifiability theo chuẩn CMU SEI:; 1. Phân tách mối quan tâm & cô lập tác động qua Strict Layering.; 2. Trừu tượng hóa lưu trữ & chiến thuật Use an Intermediary.; 3. Strategy Pattern & trì hoãn ràng buộc nâng cấp mô hình AI.; 4. Bảo vệ PII & kiểm toán truy vết gắn liền kiến trúc dữ liệu. | Rất sâu sắc, bám sát các chiến thuật kiến trúc (Tactics) của SEI. | **ĐẠT (10/10)** |
| **TỔNG ĐIỂM ƯỚC TÍNH** | **100đ** | **100đ** | **Đạt mức Xuất sắc** | | |

---

## 2. NHẬT KÝ SỬA ĐỔI CHI TIẾT (TRƯỚC / SAU)

### Sửa đổi 1: Cập nhật đường dẫn hình ảnh trong `LAB2_DIAGRAMS.md`

- **Trước:** `./layered_view.png`, `./class_diagram.png`, `./data_model.png` (ảnh nằm lẫn lộn ở gốc `LAB2/`).
- **Sau:** `./diagrams/png/layered_view.png`, `./diagrams/png/class_diagram.png`, `./diagrams/png/data_model.png`.
- **Lý do:** Sau khi phân tách mã nguồn và ảnh vào thư mục con `diagrams/png/`, đường dẫn ảnh trong báo cáo được cập nhật đồng bộ để hiển thị chính xác. Đã xác nhận tệp tồn tại 100%.

### Sửa đổi 2: Chuẩn hóa bảng tổng kết danh mục sản phẩm (Mục 6)

- **Trước:** Liệt kê các tệp nằm rải rác ở gốc `LAB2/` và tham chiếu tệp dự án cũ `LAB2/LAB2.asproj`.
- **Sau:** Cập nhật bảng mục 6 phản ánh đúng vị trí mới trong `diagrams/puml/`, `diagrams/png/`, và liên kết tới dự án dùng chung `LAB.asproj` cùng view trực quan `views/Layered View.asview`.
- **Lý do:** Giữ tính nhất quán tuyệt đối giữa tài liệu mô tả và cấu trúc hệ thống tệp thực tế.

### Sửa đổi 3: Kiểm chứng cú pháp kết xuất PlantUML

- **Thực nghiệm:** Sử dụng kịch bản Python gửi trực tiếp nội dung 3 tệp `.puml` tới máy chủ kết xuất hình ảnh `kroki.io`.
- **Kết quả:** Cả 3 sơ đồ đều biên dịch thành công, sinh ra ảnh PNG có kích thước byte và bố cục trùng khớp hoàn toàn, không có thông báo lỗi hay cảnh báo cú pháp nào.
