# BÁO CÁO TỔNG HỢP TOÀN DIỆN LAB 1 – LAB 7 (MASTER REPORT)

**Dự án:** Intelligent Medical Record System (IMRS) — Hệ thống Bệnh án Thông minh  
**Môn học:** CMU-SE 403 — Kiến trúc và Thiết kế Phần mềm (Tích hợp AI/ML)  
**Sinh viên thực hiện:** Nguyễn Văn Chinh (MSSV: 29211165254)  
**Phạm vi tài liệu:** Tổng hợp thống nhất toàn bộ 7 bài thực hành (Lab 1 đến Lab 7), mô hình ArchitectureStudio (`LAB.asproj` / `LAB.asproject` với 11 khung nhìn `.asview`), 4 bản ghi quyết định kiến trúc (`adr/0001`–`0004`), và chuẩn Docs-as-Code.

---

## 1. TỔNG QUAN HỆ THỐNG & ĐỘNG LỰC KIẾN TRÚC (ARCHITECTURAL DRIVERS)

Hệ thống IMRS được thiết kế cho môi trường bệnh viện nội bộ cô lập hoàn toàn khỏi Internet (`TC-02`: Air-Gapped LAN), vận hành trên 1 GPU NVIDIA RTX 4090 24GB VRAM (`TC-01`), sử dụng hệ sinh thái mã nguồn mở (`TC-03`: PostgreSQL 16, Qdrant 1.9, RabbitMQ 3.13, Redis 7, vLLM, Faster-Whisper, BGE-M3, BioBERT) trong ngân sách tối đa $15,000 USD (`BC-01`) và lộ trình kiểm thử lâm sàng 4 tháng (`BC-02`).

| Nhóm Driver | Mã định danh | Tóm tắt mục tiêu & ngưỡng đo lường |
| :--- | :--- | :--- |
| **Performance** | `ASR-PERF-01` | Truy vấn RAG giờ cao điểm (100 bác sĩ đồng thời): $TTFT \le 1.5$s, $p95 \le 4.0$s, tốc độ sinh $\ge 15$ tokens/s. |
| **Performance (STT)** | `ASR-STT-01` | Tải tệp ghi âm lâm sàng bất đồng bộ: `202 Accepted` $\le 120$ms, retry tối đa 3 lần trước khi vào DLQ. |
| **Security** | `ASR-SEC-01` | Bảo vệ dữ liệu y tế PII: 0% rò rỉ PII, phát hiện/chặn SQLi & Prompt Injection $\le 50$ms, 100% ghi vết `AILog`. |
| **Security (RAG)** | `ASR-RAG-01` | Phân quyền truy xuất phác đồ bằng Metadata Pre-Filtering tại Qdrant: 0% vượt quyền, Citation $\ge 95\%$. |
| **Availability** | `ASR-AVAIL-01` | Khi vLLM GPU gặp sự cố: Circuit Breaker chuyển sang CPU Fallback (`Qwen-1.5B ONNX`) trong $\le 3.0$s, 0% crash. |
| **Safety (CAAN)** | `ASR-SAFE-01` | Execution Governor (`MAX_LOOPS=5`, `MAX_TOKENS=8000`, `timeout 30s`), Docker Sandbox (`--memory=256m --cpus=0.5`, `USER sandbox`), HITL 2 pha. |
| **Modifiability / Ops** | `ASR-OPS-01` | Vòng lặp LLMOps nội bộ: Golden Set Gate, K-S Drift ($p < 0.05$, $D > 0.15$), Rollback về `N-1` $\le 30$s. |

---

## 2. TỔNG HỢP KẾT QUẢ QUA 7 BÀI THỰC HÀNH (LAB 1 – LAB 7)

### 2.1. Lab 1: Ngữ cảnh Hệ thống & Thuộc tính Chất lượng

- Báo cáo chính thức: [LAB1/LAB1_REPORT.md](LAB1/LAB1_REPORT.md) | Yêu cầu: [LAB1/REQUIREMENTS.md](LAB1/REQUIREMENTS.md).
- Xác định ranh giới hệ thống C4 Level 1 ([system_context.puml](LAB1/diagrams/puml/system_context.puml)) kết nối `HIS/EHR` (HL7 FHIR), `ClinicalKB` (5.000 PDF), tách biệt tuyệt đối khỏi Internet công cộng.

### 2.2. Lab 2: Kiến trúc Tĩnh (Layered, Class & ERD)

- Báo cáo chính thức: [LAB2/LAB2_DIAGRAMS.md](LAB2/LAB2_DIAGRAMS.md) | Đánh giá: [LAB2/REVIEW.md](LAB2/REVIEW.md).
- Chuẩn hóa 4 tầng phân lớp một chiều (`Presentation` -> `Business Logic` -> `Persistence` -> `Database`) trong [layered_view.puml](LAB2/diagrams/puml/layered_view.puml), thiết kế OOP với interface `INERExtractor` trong [class_diagram.puml](LAB2/diagrams/puml/class_diagram.puml), và mô hình ERD 5 bảng trong [data_model.puml](LAB2/diagrams/puml/data_model.puml).

### 2.3. Lab 3: Kiến trúc Động & Xử lý Bất đồng bộ (Whisper STT)

- Báo cáo chính thức: [LAB3/LAB3_DYNAMIC.md](LAB3/LAB3_DYNAMIC.md) | Đánh giá: [LAB3/REVIEW.md](LAB3/REVIEW.md).
- Tách rời luồng tải âm thanh qua RabbitMQ (`delivery_mode=2`, `prefetch=1`, Dead-Letter Queue sau 3 lần retry). Đồng bộ nhất quán [LAB3/cc_view.puml](LAB3/cc_view.puml) và [LAB3/sequence_async.puml](LAB3/sequence_async.puml) với thư mục `LAB3/diagrams/puml/`.

### 2.4. Lab 4: Thiết kế Phân hệ RAG & Phân quyền Pre-Filtering

- Báo cáo chính thức: [LAB4/LAB4_RAG_DESIGN.md](LAB4/LAB4_RAG_DESIGN.md) | ADR: [0001-chon-vector-store.md](adr/0001-chon-vector-store.md), [0002-co-che-phan-quyen-truy-xuat.md](adr/0002-co-che-phan-quyen-truy-xuat.md).
- Bổ sung sơ đồ tuần tự Mermaid `sequenceDiagram` trong tài liệu thiết kế và đồng bộ [rag_flowchart.puml](LAB4/diagrams/puml/rag_flowchart.puml) đi qua `VectorDBConnector` (gRPC 6334) để đảm bảo lọc quyền Pre-filtering tại Qdrant, loại bỏ hoàn toàn lỗi `UNDERRUN` đã chứng minh qua `LAB4/scripts/simulate_rag_verifier.py`.

### 2.5. Lab 5: C4 LLM Serving & Dynamic Batching

- Báo cáo chính thức: [LAB5/LAB5_C4_SERVING.md](LAB5/LAB5_C4_SERVING.md) | ADR: [0003-cau-hinh-dynamic-batching.md](adr/0003-cau-hinh-dynamic-batching.md) | Bảng tính: [capacity_estimation.xlsx](LAB5/capacity_estimation.xlsx).
- Chuẩn hóa tên chiến thuật theo Bass et al. (CMU SEI): `Schedule Resources`, `Bound Queue Sizes`, `Maintain Multiple Copies of Data`, `Exception Detection`, `Degradation`.
- Cập nhật [c4_level1_context.puml](LAB5/diagrams/puml/c4_level1_context.puml) bổ sung tác nhân `Bệnh nhân` và sửa chiều mũi tên chặn outbound `IMRS -> Internet`. Chuẩn hóa tham chiếu Figma Node ID `60:522`.

### 2.6. Lab 6: Đánh giá ATAM Hệ Đa tác nhân CAAN & Sandbox Guardrails

- Báo cáo chính thức: [LAB6/LAB6_EVALUATION_REPORT.md](LAB6/LAB6_EVALUATION_REPORT.md) | ADR: [0004-guardrails-cho-he-da-tac-nhan.md](adr/0004-guardrails-cho-he-da-tac-nhan.md).
- Hoàn thiện 4 bảng phân tích kịch bản `(H, H)` chuẩn ATAM với đầy đủ 6 thành phần kịch bản, `Approaches liên quan`, `Nguồn phát hiện`, `3 câu hỏi kiểm tra`, và bảng ánh xạ `Risk Theme -> Driver`.
- Chuẩn hóa cấu hình hộp cát Docker (`--memory=256m`, `--cpus=0.5`, `--network none`, `USER sandbox`, `timeout 30s`) và tham chiếu Figma Node ID `60:1605`.

### 2.7. Lab 7: Hợp nhất SAD (arc42), LLMOps & Docs-as-Code

- Tổng hợp tài liệu kiến trúc chuẩn **arc42 (12 chương)** kèm **Executive Summary** dành cho Ban Giám đốc Bệnh viện tại `docs/SAD.md`, báo cáo `LAB7/LAB7_REPORT.md`, và nhật ký phản tư `AI_LOG.md` (`L7-01`..`L7-06`).
- Thiết lập vòng lặp **LLMOps On-Premise** (`Model & Prompt Registry` -> `Golden Set Eval` -> `Human Approver` -> `Canary 10%/50%/100%` -> `Telemetry & K-S Drift` -> `Rollback N-1 <= 30s` -> `AILog`) kèm script kiểm định trôi dạt dữ liệu `LAB7/scripts/simulate_ks_drift.py`.
- Tự động hóa kiểm tra chất lượng tài liệu qua `.markdownlint.jsonc` (`{"MD013": false}`) và `.github/workflows/docs-check.yml`.

---

## 3. HỢP NHẤT MÔ HÌNH ARCHITECTURESTUDIO (`LAB.asproj` & `LAB.asproject`)

Hai tệp dự án [LAB.asproj](LAB.asproj) và [LAB.asproject](LAB.asproject) được hợp nhất đồng nhất tuyệt đối về mặt nội dung và cấu trúc Ecore/XMI:

- **Architectural Drivers:** `16` UseCaseEntities (`UCE01`–`UCE16`), `10` UseCases (`UC01`–`UC10`), `7` Quality Attribute Scenarios (Lab 1–7), `2` Business Constraints (`BC-01`–`BC-02`), `3` Technical Constraints (`TC-01`–`TC-03`).
- **Views (`11` tệp `.asview` trong `views/`):** 7 khung nhìn nền tảng (Lab 1–3) + 4 khung nhìn mở rộng (Lab 4–7: `RAG Pipeline View.asview`, `LLM Serving View.asview`, `CAAN Guardrails View.asview`, `LLMOps Lifecycle View.asview`).
- **Truy vết & Kiểm định:** `17` Mappings, `39` Assignments, `84` URI references hợp lệ (`0` broken XPath, `0` unassigned drivers, `0` raw attributes) được xác nhận vượt qua `python _archive/validate_asproj.py`.

---

## 4. TỔNG HỢP BÁO CÁO ĐỐI SOÁT LIÊN QUAN

- Đối soát Lab 1–3: [MASTER_REVIEW_REPORT_LAB1_LAB2_LAB3.md](MASTER_REVIEW_REPORT_LAB1_LAB2_LAB3.md)
- Đối soát Lab 4–6: [MASTER_REVIEW_REPORT_LAB4_LAB5_LAB6.md](MASTER_REVIEW_REPORT_LAB4_LAB5_LAB6.md)
- Kiểm tra truy vết: [TRACEABILITY_CHECK.md](TRACEABILITY_CHECK.md) | Hệ thống ADR: [0001](adr/0001-chon-vector-store.md), [0002](adr/0002-co-che-phan-quyen-truy-xuat.md), [0003](adr/0003-cau-hinh-dynamic-batching.md), [0004](adr/0004-guardrails-cho-he-da-tac-nhan.md)
- Tổng quan không gian làm việc: [README.md](README.md)
