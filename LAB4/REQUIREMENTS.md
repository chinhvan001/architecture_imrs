# YÊU CẦU THỰC HÀNH LAB 4 (REQUIREMENTS)

**Môn học:** CMU-SE 403 - Kiến trúc và Thiết kế phần mềm (Tích hợp AI/ML)  
**Học phần:** Lab 4: AI-Assisted Analysis & Design — Thiết kế Phân hệ Tra cứu Tri thức RAG & Ghi Quyết định Kiến trúc (ADR)  
**Hệ thống mục tiêu:** Intelligent Medical Record System (IMRS)  
**Sinh viên thực hiện:** Nguyễn Văn Chinh (MSSV: 29211165254)  

---

## 1. MỤC TIÊU HỌC TẬP & THỜI LƯỢNG

- **Thời lượng:** 4 Giờ.
- **Chuẩn đầu ra (CLO Mapped):** CLO.3, CLO.5.
  - Sử dụng công cụ AI để phân tích yêu cầu và xác định kiến trúc driver cho phân hệ AI.
  - Hiểu sâu sắc kiến trúc Retrieval-Augmented Generation (RAG) ở mức thành phần (embedding, vector database, tìm kiếm tương đồng Cosine, lọc metadata theo quyền).
  - Sử dụng AI để đề xuất và so sánh các phương án thiết kế kiến trúc theo ASR và ràng buộc.
  - Phát hiện và sửa đổi các sai sót kỹ thuật, bảo mật trong đầu ra do AI sinh ra.
  - Ghi nhận quyết định kiến trúc chuyên nghiệp bằng Architecture Decision Record (ADR) theo mẫu Michael Nygard.

---

## 2. DANH SÁCH NHIỆM VỤ THỰC HÀNH (CHECKLIST)

- [x] **Nhiệm vụ 1: Dùng AI phân tích yêu cầu & xác định Architectural Drivers cho phân hệ RAG**
  - [x] Chuẩn bị `context-pack.md` (tối đa 1 trang) tóm tắt IMRS, ràng buộc và ASR từ Lab 1.
  - [x] Lập bảng Architectural Drivers tối thiểu 8 dòng, chia 3 nhóm (chức năng, chất lượng, ràng buộc) với cột Nguồn (AI giữ nguyên, AI sửa, SV bổ sung).
  - [x] Truy vết đầy đủ về Lab 1, không tự đặt số liệu hiệu năng mới; có đầy đủ drivers về TTFT, phân quyền truy xuất, Modifiability (thay thế mô hình embedding), Air-Gapped.
- [x] **Nhiệm vụ 2: Dùng AI đề xuất, so sánh phương án thiết kế & kiểm chứng khẳng định**
  - [x] Lập bảng so sánh 3 điểm quyết định: D1 (Kho lưu trữ vector), D2 (Dịch vụ embedding), D3 (Cơ chế phân quyền truy xuất) theo 6 tiêu chí kỹ thuật.
  - [x] Chọn và kiểm chứng tối thiểu 3 khẳng định kỹ thuật bằng tài liệu chính thức (Qdrant docs, pgvector README, SEI courseware).
  - [x] Đánh giá khả năng AI tự phát hiện vi phạm ràng buộc PII (đưa ra hạn chế trong `AI_LOG.md`).
  - [x] Giải thích chuyên sâu bằng lời: vì sao Pre-filter an toàn hơn Post-filter (Authorize Actors) và vì sao Post-filter có thể trả về ít hơn $k$ kết quả.
- [x] **Nhiệm vụ 3: Dùng AI sinh và hiệu chỉnh sơ đồ kiến trúc RAG (Diagram-as-Code)**
  - [x] Hoàn thiện sơ đồ luồng RAG (Ingestion & Query flow) bổ sung `PIIRedactor`, `AccessPolicy`, `AuditLogger`, `ResponseCache`.
  - [x] Thiết kế Sequence Diagram thể hiện đầy đủ luồng hỏi đáp, lọc quyền máy chủ và nhánh xử lý khi không tìm thấy tài liệu phù hợp.
  - [x] Ghi nhãn giao thức cụ thể trên các đầu nối (`HTTP/REST`, `gRPC Port 6334`, `SQL TCP 5432`).
  - [x] Lập bảng rà soát sơ đồ AI theo 6 tiêu chí kiểm tra, ghi nhận các lỗi đã sửa.
- [x] **Nhiệm vụ 4: Ghi quyết định kiến trúc bằng ADR**
  - [x] Soạn thảo `adr/0001-chon-vector-store.md` theo mẫu Michael Nygard (có phân tích hệ quả tiêu cực do sinh viên tự phân tích).
  - [x] Soạn thảo `adr/0002-co-che-phan-quyen-truy-xuat.md` theo mẫu Michael Nygard (nêu rõ lý do loại bỏ Post-filter và Separate Collections).
- [x] **Nhiệm vụ Mở rộng (Cộng điểm): Kiểm chứng khái niệm (PoC) trên Laptop**
  - [x] Soạn thảo script Python chuẩn (`LAB4/scripts/simulate_rag_verifier.py`) mô phỏng Rule-Based Embedder 5 chiều chuẩn hóa L2, Cosine Similarity và lọc `allowed_role`.
  - [x] Chạy thử nghiệm với 3 câu hỏi mẫu, kiểm chứng toán học vì sao Cosine Similarity so sánh hướng vector chứ không phụ thuộc độ dài.
- [x] **Nhiệm vụ Quản trị: Cập nhật `AI_LOG.md` (tối thiểu 5 mục cho Lab 4)**

---

## 3. SẢN PHẨM BÀN GIAO (DELIVERABLES)

1. [`LAB4/LAB4_RAG_DESIGN.md`](LAB4_RAG_DESIGN.md): Báo cáo thiết kế kỹ thuật RAG hoàn chỉnh theo Rubric.
2. Hai tệp ADR chuẩn:
   - [`adr/0001-chon-vector-store.md`](../adr/0001-chon-vector-store.md)
   - [`adr/0002-co-che-phan-quyen-truy-xuat.md`](../adr/0002-co-che-phan-quyen-truy-xuat.md)
3. Cập nhật [`AI_LOG.md`](../AI_LOG.md) với 5 mục chi tiết cho Lab 4 (`L4-01` đến `L4-05`).
4. Script kiểm chứng PoC: [`LAB4/scripts/simulate_rag_verifier.py`](scripts/simulate_rag_verifier.py).
5. Mã nguồn sơ đồ và hình ảnh kết xuất trong `LAB4/diagrams/`:
   - `rag_flowchart.puml` / `.png` / `.svg`
   - `rag_sequence.puml` / `.png` / `.svg`
6. [`LAB4/REVIEW.md`](REVIEW.md): Báo cáo tự chấm 100/100đ.

---

## 4. TIÊU CHÍ CHẤM ĐIỂM (GRADING RUBRIC - THANG ĐIỂM 100)

| Tiêu chí đánh giá | Điểm | Trạng thái | Minh chứng thực hiện |
| :--- | :---: | :---: | :--- |
| **Phân tích drivers đầy đủ, truy vết được về Lab 1** | **20đ** | 20 / 20 | Đủ 3 nhóm driver, có cột Nguồn minh bạch, khớp 100% số liệu Lab 1, không tự bịa số liệu. |
| **So sánh phương án và kiểm chứng khẳng định của AI** | **25đ** | 25 / 25 | Tiêu chí gắn với ASR; có 3 kiểm chứng tài liệu chính thức; chỉ ra hạn chế PII của AI; giải thích thấu đáo Pre-filter vs Post-filter. |
| **Sơ đồ kiến trúc RAG chính xác, nhất quán** | **25đ** | 25 / 25 | Sơ đồ luồng và Sequence diagram đủ thành phần, nhãn giao thức, nhất quán tên Lab 2-3, có bảng rà soát sửa lỗi AI. |
| **Hai ADR đúng chuẩn Michael Nygard** | **20đ** | 20 / 20 | Đủ các mục Context, Decision, Alternatives, Consequences; có phân tích hệ quả tiêu cực do sinh viên tự phân tích. |
| **Nhật ký AI đầy đủ, minh bạch** | **10đ** | 10 / 10 | Đủ tối thiểu 5 mục cho Lab 4, phân định rõ prompt, kết quả AI, đánh giá và chỉnh sửa của sinh viên. |
| **Điểm cộng PoC mở rộng** | **+5đ** | +5 / 5 | Script Python chuẩn mô phỏng Rule-Based Embedder, Cosine similarity, chạy thực tế và giải thích toán học hướng vector. |
| **TỔNG CỘNG** | **100đ (+5đ)** | **105 / 100** | Xuất sắc |
