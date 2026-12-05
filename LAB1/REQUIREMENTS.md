# YÊU CẦU THỰC HÀNH LAB 1 (REQUIREMENTS)

**Môn học:** CMU-SE 403 - Kiến trúc và Thiết kế phần mềm (Tích hợp AI/ML)  
**Học phần:** Lab 1: Eliciting Architectural Drivers & Writing Concrete ASR Scenarios  
**Hệ thống mục tiêu:** Intelligent Medical Record System (IMRS)  

---

## 1. MỤC TIÊU HỌC TẬP & THỜI LƯỢNG

- **Thời lượng:** 4 Giờ.
- **Chuẩn đầu ra (CLO Mapped):** CLO.1, CLO.2.
  - Phân biệt rõ yêu cầu chức năng (Functional Requirements) và yêu cầu phi chức năng (Architectural Drivers).
  - Biên soạn kịch bản thuộc tính chất lượng (ASR Scenarios) chuẩn cấu trúc 6 thành phần của Viện Kỹ nghệ Phần mềm CMU SEI (Source, Stimulus, Artifact, Environment, Response, Response Measure).
  - Trích xuất và phân loại chính xác các ràng buộc kỹ thuật (Technical Constraints) và ràng buộc kinh doanh (Business Constraints) từ bối cảnh triển khai lâm sàng.

---

## 2. DANH SÁCH NHIỆM VỤ THỰC HÀNH (CHECKLIST)

- [x] **Nhiệm vụ 1: Phân tích Ràng buộc (Constraints Analysis)**
  - [x] Phân loại chính xác Technical Constraints (Hạ tầng 1 GPU RTX 4090 24GB VRAM, Dữ liệu bệnh nhân tuyệt đối cấm ra Internet - Air-gapped, Hệ sinh thái mã nguồn mở).
  - [x] Phân loại chính xác Business Constraints (Ngân sách tối đa 15.000 USD, Tiến độ hoàn thành & kiểm thử lâm sàng trong 4 tháng).
  - [x] Phân tích tác động kiến trúc của từng ràng buộc đối với thiết kế hệ thống IMRS.
- [x] **Nhiệm vụ 2: Biên soạn Kịch bản Thuộc tính Chất lượng (ASR Scenarios)**
  - [x] Kịch bản 1: **Performance** (Truy vấn AI RAG trong giờ cao điểm 100 kết nối đồng thời, đo lường rõ ràng TTFT và TPS).
  - [x] Kịch bản 2: **Security** (Phát hiện, ngăn chặn SQLi và Prompt Injection nhằm trích xuất thông tin bệnh án PII).
  - [x] Kịch bản 3: **Availability** (Dịch vụ LLM GPU gặp sự cố OOM/crash, tự động kích hoạt Circuit Breaker fallback sang CPU backup model).
  - [x] Cả 3 kịch bản trình bày dạng bảng đối sánh đủ 6 thành phần SEI.
- [x] **Nhiệm vụ Bổ trợ: Mô hình hóa Ngữ cảnh Hệ thống (System Context C4 Level 1)**
  - [x] Xây dựng sơ đồ phân định rõ ranh giới hệ thống IMRS, tác nhân lâm sàng và hệ thống HIS/EHR bên ngoài.

---

## 3. SẢN PHẨM BÀN GIAO (DELIVERABLES)

1. [`LAB1_REPORT.md`](LAB1_REPORT.md): Báo cáo Markdown chính thức chứa bảng phân tích ràng buộc, bảng đặc tả 3 kịch bản ASR, và sơ đồ ngữ cảnh C4 Level 1.
2. [`diagrams/puml/system_context.puml`](diagrams/puml/system_context.puml): Mã nguồn C4-PlantUML của System Context.
3. [`diagrams/png/System_Context_C4_Official.png`](diagrams/png/System_Context_C4_Official.png): Ảnh render độ phân giải cao của System Context.
4. [`assets/L1_NGUYENVANCHINH_29211165254.pdf`](assets/L1_NGUYENVANCHINH_29211165254.pdf) & [`assets/L1_NGUYENVANCHINH_29211165254.docx`](assets/L1_NGUYENVANCHINH_29211165254.docx): Bản xuất bản nộp bài chính thức của sinh viên.

---

## 4. TIÊU CHÍ CHẤM ĐIỂM (GRADING RUBRIC)

| Tiêu chí đánh giá | Điểm tối đa | Trạng thái hoàn thành | Ghi chú minh chứng |
| :--- | :---: | :---: | :--- |
| **Phân tích ràng buộc chính xác và thực tế** | **20đ** | ĐẠT (20/20) | Tách bạch bản chất kỹ thuật (TC-01..03) và kinh doanh (BC-01..02), có phân tích tác động thiết kế. |
| **Định dạng kịch bản chuẩn 6 thành phần** | **40đ** | ĐẠT (40/40) | Đủ 6 thành phần SEI: Source, Stimulus, Artifact, Environment, Response, Response Measure cho cả 3 kịch bản. |
| **Chỉ số Response Measure định lượng được** | **30đ** | ĐẠT (30/30) | Số liệu đo lường cụ thể: TTFT $\le 1.5$s, sinh $\ge 15$ tokens/s, p95 $\le 4$s; rò rỉ PII: 0%, phát hiện $\le 50$ms; chuyển đổi dự phòng $\le 3$s, crash 0%. |
| **Trình bày Markdown chuẩn hóa** | **10đ** | ĐẠT (10/10) | Định dạng GitHub Markdown chuẩn, bảng biểu rõ ràng, không lỗi chính tả, liên kết ảnh hiển thị chính xác. |
| **TỔNG CỘNG** | **100đ** | **100 / 100** | Xuất sắc |

---

## 5. LIÊN KẾT DỰ ÁN DÙNG CHUNG

- **Dự án ArchitectureStudio:** [`LAB.asproj`](../LAB.asproj) (chứa khai báo XML của UCE01..08, UC01..05, ASR-PERF/SEC/AVAIL, BC-01..02, TC-01..03).
- **Mô hình C4 cấp cao:** [`architecture.c4`](../architecture.c4) (chuẩn LikeC4 DSL).
- **Khung nhìn trực quan:** [`views/System Context.asview`](../views/System%20Context.asview).
