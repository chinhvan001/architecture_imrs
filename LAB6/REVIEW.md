# BÁO CÁO ĐÁNH GIÁ CHẤT LƯỢNG LAB 6 (SELF-REVIEW REPORT)

**Hệ thống:** Intelligent Medical Record System (IMRS) — Phân hệ CAAN  
**Môn học:** CMU-SE 403 — Kiến trúc và Thiết kế Phần mềm (Tích hợp AI/ML)  
**Sinh viên thực hiện:** Nguyễn Văn Chinh (MSSV: 29211165254)  
**Thời điểm tự chấm:** Tháng 11/2026  

---

## BẢNG TỰ CHẤM ĐIỂM THEO RUBRIC (THANG ĐIỂM 100)

| Tiêu chí đánh giá (Rubric) | Điểm tối đa | Điểm tự chấm | Minh chứng đối soát chi tiết |
| :--- | :---: | :---: | :--- |
| **1. Utility Tree hợp lý, có hiệu chỉnh ưu tiên** | **15đ** | **15 / 15** | • Cây Utility Tree gồm 10 kịch bản trải rộng trên 7 thuộc tính (Security, Safety, Reliability, Performance, Cost, Auditability, Modifiability).; • Gắn nhãn cặp (Mức quan trọng, Độ khó) rõ ràng.; • Bao gồm đầy đủ 3 kịch bản bắt buộc của đề bài.; • Có phần giải trình minh bạch việc điều chỉnh thứ tự ưu tiên (nâng Security/Safety lên H, H và hạ Cost xuống M, M) phù hợp với thực tế bệnh viện On-premise. |
| **2. Phân tích kịch bản chính xác theo ATAM** | **30đ** | **30 / 30** | • Phân tích chi tiết 4 kịch bản (H, H) theo đúng cấu trúc ATAM của CMU SEI.; • Phân định chuẩn xác và đầy đủ các yếu tố: Sensitivity Points ($S_1-S_4$), Trade-off Points ($T_1-T_4$), Risks ($R_1-R_4$) và Non-risks ($NR_1-NR_4$).; • Phát hiện chính xác 5 điểm yếu cố ý trong kiến trúc ban đầu (Lặp vô hạn, nạp thô RAG, chạy mã trực tiếp trên host OS, thiếu Human-in-the-loop, khóa Redis phẳng).; • Khái quát thành 4 Risk Themes hệ thống sâu sắc. |
| **3. Guardrails và kiến trúc cải tiến khả thi** | **25đ** | **25 / 25** | • Thiết kế máy trạng thái Execution Governor với chốt chặn cứng `MAX_GOVERNOR_LOOPS = 5`, token budget 8000, timeout 30s.; • Cấu hình Dockerfile và lệnh chạy `run_sandbox.sh` cực đoan, giải thích cặn kẽ 10 tham số bảo mật.; • Thiết kế Human-in-the-loop 2 pha (bác sĩ bấm xác nhận trên UI trước khi ghi CSDL).; • Đoạn giải trình > 400 từ thuyết phục về nguyên lý vì sao kiểm soát an toàn phải nằm ở tầng hạ tầng và mã điều phối thay vì lời dặn trong prompt.; • Script Python `simulate_execution_governor.py` chạy thực tế thành công cả 3 kịch bản. |
| **4. So sánh người – AI và phản tư** | **15đ** | **15 / 15** | • Bảng tổng hợp đối soát phân loại trung thực vào 4 nhóm: Cả hai, Chỉ nhóm, Chỉ AI, AI sai / False positive.; • Nêu ví dụ cụ thể về lỗi nguy hiểm của AI (đề xuất cờ `--privileged`, đề xuất Paxos/Raft).; • Bài phản tư gần 400 từ phân tích thấu đáo điểm mạnh, điểm yếu và 3 trường hợp không được tin AI. |
| **5. Báo cáo, ADR và nhật ký AI** | **15đ** | **15 / 15** | • Báo cáo trình bày chuyên nghiệp, sơ đồ Mermaid và PlantUML trước/sau cải tiến kết xuất thành công 100%.; • `adr/0004-guardrails-cho-he-da-tac-nhan.md` chuẩn Michael Nygard, phân tích hệ quả tiêu cực do sinh viên tự nhận định.; • `AI_LOG.md` tại gốc ghi nhận đủ 6 mục chuyên sâu cho Lab 6 (`L6-01` đến `L6-06`). |
| **TỔNG ĐIỂM LAB 6** | **100đ** | **100 / 100** | **XUẤT SẮC** |

---

## KẾT LUẬN & ĐỀ XUẤT NGHIỆM THU

Lab 6 đã hoàn thành xuất sắc việc đánh giá kiến trúc hệ đa tác nhân theo phương pháp luận ATAM chuẩn CMU SEI, thiết lập một khung bảo vệ hạ tầng (Guardrails) vững chắc cho hệ thống y tế IMRS.
