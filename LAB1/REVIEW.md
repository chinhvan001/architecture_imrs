# BÁO CÁO ĐÁNH GIÁ & TỰ CHẤM ĐIỂM LAB 1 (REVIEW)

**Học phần:** Lab 1: Eliciting Architectural Drivers & Writing Concrete ASR Scenarios  
**Hệ thống:** Intelligent Medical Record System (IMRS)  
**Tập tin kiểm tra:** [`LAB1_REPORT.md`](./LAB1_REPORT.md)  
**Thời điểm đánh giá:** 2026-10-24 08:44  

---

## 1. BẢNG ĐỐI CHIẾU VỚI RUBRIC ĐỀ BÀI (THANG ĐIỂM 100)

| Tiêu chí Rubric (Đề bài PDF) | Điểm tối đa | Điểm ước lượng | Lỗi / Thiếu sót phát hiện | Cách khắc phục / Đã sửa | Trạng thái |
| :--- | :---: | :---: | :--- | :--- | :---: |
| **1. Phân tích ràng buộc chính xác và thực tế**; - Xác định đúng bản chất từng ràng buộc kỹ thuật vs kinh doanh | **20đ** | **20đ** | Không có lỗi. Phân loại rất chuẩn xác: GPU RTX 4090, cấm kết nối Internet (PII), Open Source là Technical Constraints; Ngân sách $15.000, thời gian 4 tháng là Business Constraints. | Duy trì và gắn kèm phân tích tác động thiết kế kiến trúc. | **ĐẠT (20/20)** |
| **2. Định dạng kịch bản chuẩn 6 thành phần**; - Đủ 6 mục SEI cho mỗi kịch bản, không viết chung chung | **40đ** | **40đ** | Không thiếu thành phần. Cả 3 kịch bản (Performance, Security, Availability) đều có đủ 6 trường: Source, Stimulus, Artifact, Environment, Response, Response Measure. | Đã trình bày dạng bảng ma trận đối sánh trực quan, có thêm vai trò stakeholder và phân tích rủi ro. | **ĐẠT (40/40)** |
| **3. Chỉ số Response Measure định lượng được**; - Có số liệu đo lường cụ thể (thời gian, tỷ lệ, ngưỡng) | **30đ** | **30đ** | Không có lỗi. Số liệu định lượng rất chặt chẽ:; - Performance: TTFT $\le 1.5$s, sinh $\ge 15$ tok/s, p95 $\le 4.0$s, timeout $< 0.1\%$.; - Security: Rò rỉ PII $0\%$, phát hiện $\le 50$ms, log $100\%$.; - Availability: Failover $\le 3.0$s, crash $0\%$, cảnh báo $\le 1.0$s. | Giữ nguyên các thông số đo lường thực tế, có tính khả thi kỹ thuật cao. | **ĐẠT (30/30)** |
| **4. Trình bày Markdown chuẩn hóa**; - Đúng định dạng mã nguồn Markdown, không lỗi chính tả | **10đ** | **10đ** | Tiêu đề metadata dòng 5 ghi nhầm tên file `LAB1_NGUYENVANCHINH_REPORT.md`; trước đó chưa có ảnh sơ đồ C4 nhúng trực tiếp. | - Đã sửa dòng 5 thành `LAB1_REPORT.md` đúng chuẩn đề bài.; - Đã chèn ảnh render `System_Context_C4_Official.png` vào mục 6.5.; - Đã cập nhật liên kết tương đối đến `../LAB.asproj` và `../architecture.c4`. | **ĐẠT (10/10)** |
| **TỔNG ĐIỂM ƯỚC TÍNH** | **100đ** | **100đ** | **Đạt mức Xuất sắc** | | |

---

## 2. NHẬT KÝ SỬA ĐỔI CHI TIẾT (TRƯỚC / SAU)

### Sửa đổi 1: Chuẩn hóa tên tệp báo cáo trong header

- **Trước:** `- **Tập tin báo cáo:** LAB1_NGUYENVANCHINH_REPORT.md`
- **Sau:** `- **Tập tin báo cáo:** LAB1_REPORT.md`
- **Lý do:** Khớp chính xác với tên tệp deliverable quy định trong mục 3 (Deliverables) của đề bài PDF.

### Sửa đổi 2: Nhúng trực tiếp ảnh sơ đồ System Context C4 Level 1

- **Trước:** Mục 6.5 chỉ liệt kê danh sách liên kết tới file ảnh tuyệt đối trên ổ đĩa.
- **Sau:** Chèn mã Markdown nhúng ảnh `![System Context Diagram for IMRS](./diagrams/png/System_Context_C4_Official.png)` và bổ sung liên kết tới bản xuất bản lưu trữ `assets/L1_NGUYENVANCHINH_29211165254.pdf`.
- **Lý do:** Giúp người chấm xem trực tiếp sơ đồ trực quan ngay trên trình duyệt/GitHub preview.

### Sửa đổi 3: Chuẩn hóa liên kết tương đối dự án dùng chung

- **Trước:** Các liên kết trỏ tới đường dẫn tuyệt đối `file:///e:/.../LAB1.asproj` (không tồn tại sau khi hợp nhất).
- **Sau:** Trỏ tương đối chuẩn xác về `../LAB.asproj` và `../architecture.c4`.
- **Lý do:** Đảm bảo tính khả chuyển của repository khi clone sang máy khác.
