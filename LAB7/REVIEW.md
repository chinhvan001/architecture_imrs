# BÁO CÁO ĐÁNH GIÁ CHẤT LƯỢNG LAB 7 (SELF-REVIEW REPORT)

**Hệ thống:** Intelligent Medical Record System (IMRS)  
**Môn học:** CMU-SE 403 — Kiến trúc và Thiết kế Phần mềm (Tích hợp AI/ML)  
**Sinh viên thực hiện:** Nguyễn Văn Chinh (MSSV: 29211165254)  
**Thời điểm tự chấm:** Tháng 12/2026

---

## BẢNG TỰ CHẤM ĐIỂM THEO RUBRIC (THANG ĐIỂM 100)

| Tiêu chí đánh giá (Rubric) | Điểm tối đa | Điểm tự chấm | Minh chứng đối soát chi tiết |
| :--- | :---: | :---: | :--- |
| **1. Độ đầy đủ và nhất quán của SAD theo arc42** | **30đ** | **30 / 30** | [`docs/SAD.md`](../docs/SAD.md) hoàn chỉnh đủ 12 mục arc42 từ Introduction & Goals đến Glossary; ma trận truy vết `ASR \| ADR \| Component \| Diagram` đầy đủ; có dấu vết chỉnh sửa thủ công `<!-- SV -->` và 0 thẻ `[CẦN BỔ SUNG]`. |
| **2. Khung nhìn vận hành LLMOps** | **20đ** | **20 / 20** | Vòng đời khép kín Air-Gapped gồm Model & Prompt Registry, Golden Set Eval Gate, Human Approval, Rollback, Telemetry và Retrain/Reindex Loop; sơ đồ C4 Container [`llmops_lifecycle.puml`](./diagrams/puml/llmops_lifecycle.puml) tuân thủ danh sách kiểm tra `c4-model`, xuất thành công `.png` và `.svg`; có ngưỡng Golden Set, Telemetry cụ thể và kiểm định K-S Data Drift kèm phụ lục số liệu. |
| **3. Docs-as-code hoạt động** | **15đ** | **10 / 15** *(Chờ Gate 5)* | Đạt cục bộ (10đ): [`.markdownlint.jsonc`](../.markdownlint.jsonc), [`.markdownlint-cli2.jsonc`](../.markdownlint-cli2.jsonc), [`.markdownlintignore`](../.markdownlintignore) và [`.github/workflows/docs-check.yml`](../.github/workflows/docs-check.yml) hoàn chỉnh; chạy `markdownlint-cli2` trên 38 tệp đạt 0 lỗi, ADR & secret scan đạt 100%. Phần còn thiếu (5đ): *\[Chờ Gate 5 Push GitHub để chụp minh chứng `ci_fail` / `ci_pass` trên GitHub Actions\]*. |
| **4. Chất lượng viết cho nhiều đối tượng** | **15đ** | **15 / 15** | Executive Summary ($\le 650$ từ) truyền đạt rõ giá trị nghiệp vụ và an toàn y tế cho lãnh đạo bệnh viện; bảng so sánh phong cách viết Dual-audience giúp phân tách rạch ròi ngôn ngữ điều hành và ngôn ngữ kỹ thuật. |
| **5. Nhật ký AI, phản tư và peer review** | **20đ** | **15 / 20** *(Chờ Gate 5)* | Đạt cục bộ (15đ): [`AI_LOG.md`](../AI_LOG.md) ghi nhận 27 mục Lab 4–7 (`L7-01` đến `L7-06`), bài phản tư ($\ge 300$ từ) và AI Review nội bộ hoàn chỉnh. Phần còn thiếu (5đ): *\[Chờ Gate 5 Push GitHub & mở Peer Review PR chéo nhận $\ge 5$ nhận xét\]*. |
| **TỔNG ĐIỂM LAB 7** | **100đ** | **90 / 100** *(Nội bộ xong; chờ Gate 5)* | **ĐẠT CỤC BỘ 100%; CÒN 2 MINH CHỨNG GITHUB CHỜ PUSH GATE 5** |

---

## KẾT LUẬN & ĐỀ XUẤT NGHIỆM THU

Hồ sơ Lab 7 đã hoàn tất toàn diện ở phạm vi repository cục bộ (arc42 `docs/SAD.md`, LLMOps View + Figma C4 + K-S Drift, Docs-as-Code config & CI workflow, 27 mục `AI_LOG.md` & bài phản tư). Hai minh chứng ngoại tuyến trên GitHub (`ci_fail`/`ci_pass` screenshot và Peer Review PR) sẽ được bổ sung ngay sau khi người dùng phê duyệt bước đẩy mã lên GitHub tại Gate 5.
