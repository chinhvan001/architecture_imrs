# YÊU CẦU THỰC HÀNH LAB 6 (REQUIREMENTS)

**Môn học:** CMU-SE 403 - Kiến trúc và Thiết kế phần mềm (Tích hợp AI/ML)  
**Học phần:** Lab 6: AI-Assisted Architecture Evaluation — Đánh giá Kiến trúc Hệ Đa tác nhân (Multi-Agent) theo Phương pháp ATAM Rút Gọn  
**Hệ thống mục tiêu:** Intelligent Medical Record System (IMRS) — Phân hệ CAAN  
**Sinh viên thực hiện:** Nguyễn Văn Chinh (MSSV: 29211165254)  

---

## 1. MỤC TIÊU HỌC TẬP & THỜI LƯỢNG

- **Thời lượng:** 5 Giờ.
- **Chuẩn đầu ra (CLO Mapped):** CLO.3, CLO.5.
  - Hiểu sâu sắc kiến trúc điều phối hệ đa tác nhân (Multi-Agent Systems: Centralized Orchestrator, Tool Calling, Shared Memory / Blackboard, ReAct Loop).
  - Nhận diện các rủi ro kiến trúc đặc thù của hệ agentic: Vòng lặp vô hạn (Infinite Loops), Tấn công đầu độc ngữ cảnh (Indirect Prompt Injection), Thoát hộp cát thực thi mã (Remote Code Execution / Privilege Escalation), và Rủi ro thao tác sai lệch dữ liệu y tế khi thiếu Human-in-the-loop.
  - Áp dụng phương pháp đánh giá kiến trúc ATAM (Architecture Tradeoff Analysis Method) của CMU SEI: Xây dựng Utility Tree, phân tích kịch bản (H, H), xác định Risks, Non-risks, Sensitivity Points, Trade-off Points và Risk Themes.
  - Sử dụng AI làm người phản biện đối kháng (Red-team Reviewer) và phát hiện các hạn chế / false positives của AI.
  - Thiết kế giải pháp bảo vệ an toàn (Guardrails) ở cấp hạ tầng và bộ điều phối: Execution Governor, Sandbox Docker cô lập, Human-in-the-loop, Least Privilege, Audit Logging.
  - Ghi nhận quyết định kiến trúc bằng ADR-0004: Thiết kế Guardrails cho hệ đa tác nhân.

---

## 2. DANH SÁCH NHIỆM VỤ THỰC HÀNH (CHECKLIST)

- [x] **Nhiệm vụ 1: Trình bày kiến trúc và nhận diện Architectural Approaches**
  - [x] Mô tả kiến trúc ban đầu của Clinical Assistant Agent Network (CAAN) với 5 tác nhân: `OrchestratorAgent`, `SummaryAgent`, `DrugInteractionAgent`, `SchedulingAgent`, `DataAnalysisAgent` và `Redis` shared state.
  - [x] Xác định 4 Architectural Approaches chuẩn hóa: Orchestrator–Worker, Blackboard / Shared Repository, Tool Use (Function Calling), ReAct loop.
- [x] **Nhiệm vụ 2: Xây dựng Utility Tree với AI**
  - [x] Thiết lập cây Utility Tree với 7 thuộc tính: Security, Safety, Reliability, Performance, Cost, Auditability, Modifiability.
  - [x] Gắn nhãn cặp (Mức quan trọng, Độ khó) theo thang H/M/L cho tối thiểu 8 kịch bản.
  - [x] Bắt buộc bao gồm 3 kịch bản: Lặp vô hạn khi công cụ lỗi; Indirect Prompt Injection qua RAG PDF; Code Execution đọc trộm file hệ thống.
  - [x] Điều chỉnh ưu tiên phù hợp với bối cảnh bệnh viện: Nâng Security & Safety lên (H, H), hạ Cost xuống (M, M).
- [x] **Nhiệm vụ 3: Phân tích 4 kịch bản (H, H) bằng ATAM & AI Red-team**
  - [x] Phân tích kịch bản 1: Lặp vô hạn / DoS khi công cụ ngoại vi lỗi liên tục.
  - [x] Phân tích kịch bản 2: Tấn công Indirect Prompt Injection qua tài liệu phác đồ RAG.
  - [x] Phân tích kịch bản 3: DataAnalysisAgent sinh mã độc đọc trộm file cấu hình hoặc thoát container.
  - [x] Phân tích kịch bản 4: Tự động ghi đè lịch khám lâm sàng mà không có sự phê duyệt của bác sĩ.
  - [x] Xác định rõ ràng các Risks (R), Non-risks (NR), Sensitivity Points (S), Trade-off Points (T) và Risk Themes.
- [x] **Nhiệm vụ 4: Thiết kế Guardrails và kiến trúc cải tiến**
  - [x] Thiết kế **Execution Governor**: Máy trạng thái kiểm soát số vòng lặp tối đa `MAX_GOVERNOR_LOOPS = 5`, giới hạn ngân sách token giả lập và timeout cứng.
  - [x] Thiết kế **Sandbox Docker** cho `DataAnalysisAgent`: Dockerfile mẫu chạy user không quyền (`nobody`), lệnh chạy cô lập `--net=none`, `--read-only`, `--tmpfs`, `--cap-drop=ALL`, `--security-opt=no-new-privileges`. Giải thích từng tham số chống lại mối đe dọa nào.
  - [x] Thiết kế **Human-in-the-loop**: Bác sĩ bắt buộc phải bấm nút xác nhận trên Web UI trước khi lệnh ghi lịch khám hoặc sửa bệnh án được thực thi.
  - [x] Áp dụng **Least privilege**, cô lập Redis key theo phiên (`task:<patient_id>:<session_id>:<task_id>`), coi tài liệu RAG là dữ liệu không tin cậy (Untrusted Data).
  - [x] Soạn bài giải trình tối thiểu 300 từ: Vì sao kiểm soát an toàn phải nằm ở tầng hạ tầng và mã điều phối thay vì chỉ dựa vào prompt của LLM.
  - [x] Viết script Python mô phỏng máy trạng thái Execution Governor (`simulate_execution_governor.py`).
- [x] **Nhiệm vụ 5: So sánh đánh giá giữa Người và AI & Phản tư**
  - [x] Bảng tổng hợp đối soát 4 nhóm phát hiện: Chỉ nhóm, Chỉ AI, Cả hai, AI sai (False positive / Bad advice).
  - [x] Bài phản tư (Reflection) tối thiểu 1/2 trang: Điểm mạnh, điểm yếu của AI trong đánh giá kiến trúc; khi nào không nên tin AI.
- [x] **Nhiệm vụ Quản trị: Soạn ADR-0004 & Cập nhật `AI_LOG.md` (tối thiểu 6 mục cho Lab 6)**

---

## 3. SẢN PHẨM BÀN GIAO (DELIVERABLES)

1. [`LAB6/LAB6_EVALUATION_REPORT.md`](LAB6_EVALUATION_REPORT.md): Báo cáo đánh giá kiến trúc toàn diện theo ATAM rút gọn.
2. Quyết định kiến trúc ADR: [`adr/0004-guardrails-cho-he-da-tac-nhan.md`](../adr/0004-guardrails-cho-he-da-tac-nhan.md).
3. Thư mục cấu hình Sandbox:
   - [`LAB6/sandbox/Dockerfile`](sandbox/Dockerfile)
   - [`LAB6/sandbox/run_sandbox.sh`](sandbox/run_sandbox.sh)
4. Script Python mô phỏng: [`LAB6/scripts/simulate_execution_governor.py`](scripts/simulate_execution_governor.py).
5. Sơ đồ kiến trúc trước và sau cải tiến trong `LAB6/diagrams/`:
   - `caan_initial_architecture.puml` / `.png` / `.svg`
   - `caan_hardened_architecture.puml` / `.png` / `.svg`
6. [`LAB6/REVIEW.md`](REVIEW.md): Báo cáo tự chấm 100/100đ.
