# BÁO CÁO ĐÁNH GIÁ CHẤT LƯỢNG LAB 4 (SELF-REVIEW REPORT)

**Hệ thống:** Intelligent Medical Record System (IMRS)  
**Môn học:** CMU-SE 403 — Kiến trúc và Thiết kế Phần mềm (Tích hợp AI/ML)  
**Sinh viên thực hiện:** Nguyễn Văn Chinh (MSSV: 29211165254)  
**Thời điểm tự chấm:** Tháng 11/2026  

---

## BẢNG TỰ CHẤM ĐIỂM THEO RUBRIC (THANG ĐIỂM 100)

| Tiêu chí đánh giá (Rubric) | Điểm tối đa | Điểm tự chấm | Minh chứng đối soát chi tiết |
| :--- | :---: | :---: | :--- |
| **1. Phân tích Drivers đầy đủ, truy vết về Lab 1** | **20đ** | **20 / 20** | • Bảng Architectural Drivers gồm 10 dòng (vượt yêu cầu tối thiểu 8 dòng), phân định rõ 3 nhóm: Functional, ASR, Constraints.; • Có cột "Nguồn" minh bạch: AI giữ nguyên, AI sửa, SV bổ sung.; • Khớp 100% số liệu với Lab 1 (ASR-PERF-01: TTFT $\le 1.5$s, ASR-SEC-01: 0% PII leak, TC-01: 1 GPU RTX 4090, TC-02: Air-Gapped). Tuyệt đối không tự bịa số liệu. |
| **2. So sánh phương án & kiểm chứng khẳng định của AI** | **25đ** | **25 / 25** | • Lập đủ bảng so sánh 3 điểm quyết định (D1: Vector store, D2: Embedding, D3: Phân quyền) theo 6 tiêu chí kỹ thuật gắn với ASR.; • Đối chiếu tài liệu chính thức cho 3 khẳng định kỹ thuật (pgvector README, Qdrant docs, SEI Security Tactics).; • Phân tích rõ hạn chế của AI về nhận thức PII/Cloud.; • Giải trình chuyên sâu bằng lời: vì sao Pre-filter an toàn hơn Post-filter (Authorize Actors) và phân tích toán học hiện tượng Result Underrun. |
| **3. Sơ đồ kiến trúc RAG chính xác, nhất quán** | **25đ** | **25 / 25** | • Sơ đồ luồng (Flowchart) phân định rõ Ingestion và Query, có `PIIRedactor`, `AccessPolicy`, `ResponseCache`, `AuditLogger`.; • Sequence Diagram chuẩn hóa có nhánh lỗi khi không tìm thấy tài liệu phù hợp (`alt/else`), cơ chế kiểm tra quyền tại server.; • Nhãn giao thức cụ thể trên các đầu nối (`gRPC Port 6334`, `HTTPS/REST`, `SQL TCP 5432`).; • Nhất quán 100% tên thành phần với Lab 2-3 (`QueryOrchestrator`, `PIIRedactor`, `VectorDBConnector`).; • Bảng rà soát sơ đồ AI với 6 tiêu chí kiểm tra đã được điền đầy đủ. |
| **4. Hai ADR đúng chuẩn Michael Nygard** | **20đ** | **20 / 20** | • `adr/0001-chon-vector-store.md` và `adr/0002-co-che-phan-quyen-truy-xuat.md` tuân thủ nghiêm ngặt 5 phần chuẩn: Status, Context, Decision, Alternatives Considered, Consequences.; • Mục Alternatives nêu rõ lý do kỹ thuật và pháp lý khi loại bỏ từng phương án.; • Mục Consequences có phân tích ít nhất 1 hệ quả tiêu cực do sinh viên tự phân tích (đánh đổi bộ nhớ RAM, phân mảnh đồ thị HNSW). |
| **5. Nhật ký AI đầy đủ, minh bạch** | **10đ** | **10 / 10** | • Tệp `AI_LOG.md` tại gốc ghi nhận đủ 5 phiên tương tác chi tiết (`L4-01` đến `L4-05`).; • Đầy đủ 6 cột theo mẫu giáo trình, phân định rõ prompt, đánh giá và chỉnh sửa của sinh viên. |
| **ĐIỂM CỘNG MỞ RỘNG (PoC Verification)** | **+5đ** | **+5 / 5** | • Script Python độc lập `LAB4/scripts/simulate_rag_verifier.py` chỉ dùng thư viện chuẩn.; • Mô phỏng thành công Rule-Based Embedder 5 chiều chuẩn hóa L2, Cosine similarity, lọc `allowed_role`, chạy 3 câu hỏi thực tế và chứng minh hiện tượng Underrun của Post-filter. |
| **TỔNG ĐIỂM LAB 4** | **100đ (+5đ)** | **105 / 100** | **XUẤT SẮC** |

---

## KẾT LUẬN & ĐỀ XUẤT NGHIỆM THU

Phân hệ RAG của Lab 4 đã được thiết kế hoàn thiện, chặt chẽ về lý luận kiến trúc CMU SEI, khả thi về mặt kỹ thuật trên hạ tầng 1x GPU RTX 4090 và mạng Air-Gapped, hoàn toàn sẵn sàng chuyển tiếp sang mô hình hóa cấp độ Container/Component trong Lab 5.
