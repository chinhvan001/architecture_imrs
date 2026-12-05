# YÊU CẦU THỰC HÀNH LAB 7 (REQUIREMENTS)

**Môn học:** CMU-SE 403 - Kiến trúc và Thiết kế phần mềm (Tích hợp AI/ML)  
**Học phần:** Lab 7: AI-Assisted Architecture Documentation — Hồ sơ Kiến trúc (SAD) theo arc42, Khung nhìn Vận hành LLMOps và Docs-as-Code  
**Hệ thống mục tiêu:** Intelligent Medical Record System (IMRS)  
**Sinh viên thực hiện:** Nguyễn Văn Chinh (MSSV: 29211165254)

---

## 1. MỤC TIÊU HỌC TẬP & THỜI LƯỢNG

- **Thời lượng:** 5 Giờ.
- **Chuẩn đầu ra (CLO Mapped):** CLO.3, CLO.5.
  - Tích hợp toàn bộ sản phẩm kiến trúc từ Lab 1–6 thành Hồ sơ Kiến trúc Phần mềm (`docs/SAD.md`) theo chuẩn arc42 (đủ 12 mục) kèm Ma trận truy vết `ASR -> ADR -> Component -> Diagram`.
  - Áp dụng quy trình **Nháp – Kiểm – Sửa** với sự hỗ trợ của AI để bảo đảm mọi con số, định danh thành phần và khẳng định kỹ thuật đều có nguồn truy vết rõ ràng.
  - Thực hành viết tài liệu cho nhiều đối tượng (Dual-audience): Executive Summary ($\le 650$ từ) dành cho Ban Giám đốc bệnh viện và đặc tả kỹ thuật cho đội ngũ phát triển.
  - Thiết kế khung nhìn vận hành **LLMOps** khép kín trong môi trường Air-Gapped: Model & Prompt Registry, Golden Set Evaluation Gate, Telemetry & Alerting, Data Drift Detection (kiểm định Kolmogorov–Smirnov), Human Approval và Rollback.
  - Thiết lập quy trình **Docs-as-Code** với Markdownlint và GitHub Actions CI tự động kiểm tra chất lượng tài liệu, cấu trúc ADR 4 mục và quét lộ khóa bí mật.

---

## 2. DANH SÁCH NHIỆM VỤ THỰC HÀNH (CHECKLIST)

- [x] **Nhiệm vụ 1: Dựng khung SAD theo arc42 và ma trận truy vết**
  - [x] Thiết lập `docs/SAD.md` với đầy đủ 12 mục chuẩn arc42 ánh xạ tới sản phẩm Lab 1–6.
  - [x] Lập Ma trận truy vết `ASR | ADR | Component | Diagram` chứng minh mọi ASR đều được giải quyết.
- [x] **Nhiệm vụ 2: Soạn nội dung theo quy trình Nháp – Kiểm – Sửa**
  - [x] Đánh dấu kiểm chứng thủ công bằng thẻ `<!-- SV ... -->` và dọn sạch 100% thẻ `[CẦN BỔ SUNG]`.
  - [x] Hoàn thiện Executive Summary ($\le 650$ từ) và bảng so sánh phong cách viết 2 đối tượng (Dual-audience).
- [x] **Nhiệm vụ 3: Thiết kế khung nhìn vận hành LLMOps**
  - [x] Mô tả chi tiết Model & Prompt Registry, Golden Set thresholds, Telemetry thresholds, Rollback và Human Approval.
  - [x] Vẽ sơ đồ vòng đời LLMOps bằng C4-PlantUML ([`llmops_lifecycle.puml`](./diagrams/puml/llmops_lifecycle.puml)) tuân thủ danh sách kiểm tra `c4-model`, xuất `.png` và `.svg`.
  - [x] Bổ sung kiểm định Data Drift Kolmogorov–Smirnov (`simulate_ks_drift.py`) kèm kết quả `d_stat` và `p_value` vào phụ lục SAD.
- [x] **Nhiệm vụ 4: Thiết lập Docs-as-Code và kiểm tra tài liệu tự động**
  - [x] Tạo cấu hình [`.markdownlint.jsonc`](../.markdownlint.jsonc) (`{"MD013": false}`) và [`.markdownlintignore`](../.markdownlintignore).
  - [x] Tạo workflow [`.github/workflows/docs-check.yml`](../.github/workflows/docs-check.yml) kiểm tra `markdownlint-cli2`, cấu trúc 4 mục ADR và quét khóa bí mật.
- [x] **Nhiệm vụ 5: AI Review, Peer Review & Nhật ký tổng hợp**
  - [x] Rà soát nhất quán thuật ngữ, kiểm tra liên kết tương đối không phụ thuộc đường dẫn máy cục bộ.
  - [x] Cập nhật [`AI_LOG.md`](../AI_LOG.md) bổ sung 6 mục Lab 7 (`L7-01` đến `L7-06`), nâng tổng số lên 27 mục và hoàn thiện bài phản tư 1 trang cho chuỗi Lab 4–7.

---

## 3. SẢN PHẨM BÀN GIAO (DELIVERABLES)

1. Hồ sơ kiến trúc phần mềm tổng hợp: [`docs/SAD.md`](../docs/SAD.md).
2. Báo cáo thực hành Lab 7: [`LAB7_REPORT.md`](./LAB7_REPORT.md).
3. Báo cáo tự đánh giá: [`REVIEW.md`](./REVIEW.md).
4. Sơ đồ vòng đời LLMOps (C4 Container View, Air-Gapped):
   - Mã nguồn PlantUML: [`llmops_lifecycle.puml`](./diagrams/puml/llmops_lifecycle.puml)
   - Ảnh kết xuất: [`llmops_lifecycle.png`](./diagrams/png/llmops_lifecycle.png) và [`llmops_lifecycle.svg`](./diagrams/svg/llmops_lifecycle.svg)
5. Script mô phỏng kiểm định Data Drift: [`simulate_ks_drift.py`](./scripts/simulate_ks_drift.py).
6. Cấu hình Docs-as-Code: [`.markdownlint.jsonc`](../.markdownlint.jsonc), [`.markdownlintignore`](../.markdownlintignore), [`.github/workflows/docs-check.yml`](../.github/workflows/docs-check.yml).
7. Nhật ký AI và bài phản tư tổng kết Lab 4–7: [`AI_LOG.md`](../AI_LOG.md).
