# BÁO CÁO THỰC HÀNH LAB 7: HỒ SƠ KIẾN TRÚC (SAD), LLMOps & DOCS-AS-CODE

**Môn học:** CMU-SE 403 - Kiến trúc và Thiết kế phần mềm (Tích hợp AI/ML)  
**Hệ thống mục tiêu:** Intelligent Medical Record System (IMRS)  
**Sinh viên thực hiện:** Nguyễn Văn Chinh (MSSV: 29211165254)  
**Đơn vị:** Viện Đào tạo Quốc tế (OIE) - Đại học Duy Tân

---

## 1. TỔNG QUAN & TÍCH HỢP HỒ SƠ KIẾN TRÚC ARC42

Lab 7 đóng vai trò tổng hợp toàn bộ kết quả phân tích, thiết kế và đánh giá từ Lab 1 đến Lab 6 vào một tài liệu kiến trúc thống nhất tại [`docs/SAD.md`](../docs/SAD.md) theo chuẩn 12 mục của **arc42**.

### 1.1. Ánh xạ 12 mục arc42 và Quy trình Nháp – Kiểm – Sửa

- Mọi mục từ `1. Introduction & Goals` đến `12. Glossary` được xây dựng bằng quy trình **Nháp – Kiểm – Sửa**:
  1. **Nháp:** AI tổng hợp cấu trúc và nội dung sơ bộ từ các báo cáo Lab 1–6 và các ADR (`0001` đến `0004`).
  2. **Kiểm:** Sinh viên đối chiếu từng con số (TTFT $\le 1.5$s, Fallback CPU $\le 3$s, `MAX_GOVERNOR_LOOPS = 5`, `MAX_EXECUTION_TIMEOUT = 30s`, Batch 4/8) và từng định danh thành phần với sơ đồ C4 Level 1–3.
  3. **Sửa:** Loại bỏ các số liệu do AI tự sáng tác, chuẩn hóa thuật ngữ theo Glossary, bổ sung thẻ đánh dấu `<!-- SV -->` tại các đoạn đã hiệu chỉnh và xóa sạch toàn bộ thẻ `[CẦN BỔ SUNG]`.
- **Ma trận truy vết:** Thiết lập bảng đối chiếu `ASR -> ADR -> Component -> Diagram` bảo đảm không có yêu cầu chất lượng nào bị bỏ sót.

### 1.2. Viết cho nhiều đối tượng (Dual-Audience Writing)

- **Executive Summary ($\le 650$ từ):** Trình bày cho Ban Giám đốc bệnh viện bằng ngôn ngữ nghiệp vụ (an toàn bệnh nhân, vận hành nội bộ Air-Gapped không phụ thuộc Internet, thời gian phản hồi nhanh, kiểm soát rủi ro pháp lý), loại bỏ hoàn toàn biệt ngữ hạ tầng.
- **Tài liệu kỹ thuật & Bảng so sánh phong cách:** Đối chiếu trực tiếp cách diễn đạt giữa góc nhìn Lãnh đạo và góc nhìn Kỹ sư kiến trúc trong cùng một hồ sơ.

---

## 2. KHUNG NHÌN VẬN HÀNH LLMOPS (AIR-GAPPED)

Khung nhìn LLMOps được thiết kế theo vòng đời khép kín hoàn toàn trong mạng nội bộ bệnh viện (tuân thủ ràng buộc kỹ thuật **TC-02 Air-Gapped**), minh họa chi tiết trong sơ đồ C4 Container bên dưới:

![Vòng đời Vận hành LLMOps IMRS](./diagrams/png/llmops_lifecycle.png)

![Kiến trúc Khép kín LLMOps Figma](./diagrams/figma_c4_llmops.png)

- **Mã nguồn & Ảnh sơ đồ:** [`llmops_lifecycle.puml`](./diagrams/puml/llmops_lifecycle.puml) | **Vector SVG (PlantUML):** [`llmops_lifecycle.svg`](./diagrams/svg/llmops_lifecycle.svg) | **Vector SVG (Figma C4):** [`figma_c4_llmops.svg`](./diagrams/figma_c4_llmops.svg) | **PNG Figma:** [`figma_c4_llmops.png`](./diagrams/figma_c4_llmops.png)

### 2.1. Các thành phần và ngưỡng kiểm soát chính

1. **Model & Prompt Registry:** Quản lý phiên bản mô hình LLM/Embedding và các tệp system prompt YAML trên **MLflow 2.x + Git nội bộ**, gắn mã băm SHA-256 để truy vết chính xác phiên bản nào đã sinh ra câu trả lời trong `ai_audit_logs`.
2. **Pre-Deployment Evaluation Gate (Golden Set):** Mọi thay đổi mô hình hoặc prompt đều phải vượt qua bộ kiểm thử **200 ca lâm sàng mẫu** (140 câu tra cứu phác đồ có trích dẫn, 40 câu ngoài phạm vi / trái thẩm quyền, 20 câu bẫy Prompt Injection) trước khi được phép phát hành:
   - `Faithfulness >= 0.85`
   - `Hallucination Rate <= 0.05` (`<= 5.0%`)
   - `Citation Accuracy >= 95.0%`
   - `Từ chối câu hỏi ngoài phạm vi / trái quyền >= 98.0%`
   - `Rò rỉ PII / vượt thẻ <untrusted_clinical_data> = 0.0%`
   - `TTFT p95 <= 1.50 s` (theo ASR-PERF-01)
3. **Human Approval & Rollback:** Sau khi đạt ngưỡng Golden Set, Kỹ sư AI / Kiến trúc sư thực hiện phê duyệt thủ công (Human Approval) để đẩy cấu hình sang `LLM Serving Gateway`. Nếu phát sinh bất thường sau triển khai, hệ thống hỗ trợ **Rollback tức thời (`<= 30s`)** về phiên bản ổn định liền trước.
4. **Telemetry & Alerting:** Giám sát liên tục qua Prometheus, Grafana, Loki và bảng `AILog` với hai mức ngưỡng thống nhất cùng [`docs/SAD.md`](../docs/SAD.md):
   - `TTFT p95 (RAG)`: Warn `> 1.40 s` / Critical `> 1.50 s`
   - `Độ trễ phản hồi p95`: Warn `> 2.00 s` (RAG đơn) / `> 3.50 s` (toàn luồng); Critical `> 4.00 s`
   - `Fallback Rate (CPU)`: Warn `> 2.0%` / Critical `> 5.0%` trong 5 phút liên tiếp
   - `Average Agent Steps`: Warn `> 3.5 bước` / Critical `> 4.0 bước` (tiệm cận ngưỡng cứng `MAX_GOVERNOR_LOOPS = 5`)
   - `Negative Doctor Feedback`: Warn `> 5.0%` / Critical `> 10.0%` theo ngày
5. **Phát hiện trôi lệch dữ liệu (Data Drift) bằng kiểm định Kolmogorov–Smirnov:**
   - Định kỳ so sánh phân phối truy vấn lâm sàng giữa giai đoạn tham chiếu (`Baseline`, $n = 120$) và giai đoạn hiện tại (`Current`, $n = 120$) bằng script thuần thư viện chuẩn [`simulate_ks_drift.py`](./scripts/simulate_ks_drift.py).
   - Khi `p_value < 0.05` và `d_stat > 0.15`, hệ thống bác bỏ giả thuyết $H_0$, phát cảnh báo Data Drift để kích hoạt chu trình hậu kiểm, bổ sung Golden Set và tái chỉ mục Qdrant.

---

## 3. QUY TRÌNH DOCS-AS-CODE & KIỂM TRA TỰ ĐỘNG (CI)

Hệ thống tài liệu được quản lý như mã nguồn (Docs-as-Code) với 3 lớp kiểm tra tự động:

1. **Cấu hình Markdownlint:**
   - [`.markdownlint.jsonc`](../.markdownlint.jsonc) thiết lập `{"MD013": false}` để không giới hạn độ dài dòng đối với các bảng kiến trúc và đường dẫn dài.
   - [`.markdownlint-cli2.jsonc`](../.markdownlint-cli2.jsonc) ánh xạ cấu hình `config` và danh sách `ignores` cho `markdownlint-cli2`.
   - [`.markdownlintignore`](../.markdownlintignore) loại trừ các thư mục tham chiếu và lưu trữ (`.agents/`, `ArchitectureStudio1/`, `_archive/`, `SUBMISSION/`, `tests/`, `.worktrees/`).
2. **Workflow GitHub Actions ([`docs-check.yml`](../.github/workflows/docs-check.yml)):**
   - Tự động kích hoạt khi `push` vào `main` hoặc mở `pull_request`.
   - Bước 1 (`Lint Markdown`): Chạy `npx --yes markdownlint-cli2 "**/*.md"` bảo đảm 0 lỗi định dạng.
   - Bước 2 (`Kiểm tra cấu trúc ADR`): Kiểm tra mọi tệp trong `adr/*.md` phải có đủ 4 mục chuẩn Michael Nygard (`## Status`, `## Context`, `## Decision`, `## Consequences`).
   - Bước 3 (`Quét lộ khóa bí mật`): Quét biểu thức chính quy `sk-[A-Za-z0-9_-]{20,}` trên toàn bộ tệp `.md` và `.py` để ngăn rò rỉ API key.

---

## 4. RÀ SOÁT CHẤT LƯỢNG & NHẬT KÝ AI

- **Kiểm tra chéo & Liên kết khả chuyển:** Toàn bộ liên kết nội bộ trong tài liệu Lab 7 sử dụng đường dẫn tương đối (`../docs/SAD.md`, `../AI_LOG.md`, `./diagrams/png/llmops_lifecycle.png`), loại bỏ hoàn toàn đường dẫn tuyệt đối theo hệ điều hành cục bộ.
- **Nhật ký AI & Phản tư:** Đã cập nhật [`AI_LOG.md`](../AI_LOG.md) với 6 mục tương tác chuyên sâu cho Lab 7 (`L7-01` đến `L7-06`), nâng tổng số lượt tương tác chuỗi Lab 4–7 lên **27 mục**, kèm bài phản tư 1 trang đúc kết giới hạn của AI và trách nhiệm của kiến trúc sư phần mềm.
- **Trạng thái kiểm định nội bộ vs Tác vụ GitHub ngoài repo:** Mọi kiểm tra cục bộ (`markdownlint-cli2` 0 lỗi, kiểm tra ADR 4 mục, quét khóa bí mật, `pytest`, kiểm định `LAB.asproj`) đã chạy đạt hoàn toàn trên máy cục bộ. Hai đầu việc cần tương tác GitHub bên ngoài — gồm chạy workflow CI thật trên GitHub Actions (`ci_fail` / `ci_pass`) và mở Peer Review PR chéo ngoài (`>= 5` comments) — đang được giữ ở trạng thái **chờ phê duyệt Gate 5 của người dùng** trước khi đẩy mã lên remote.
