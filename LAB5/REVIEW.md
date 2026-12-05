# BÁO CÁO ĐÁNH GIÁ CHẤT LƯỢNG LAB 5 (SELF-REVIEW REPORT)

**Hệ thống:** Intelligent Medical Record System (IMRS)  
**Môn học:** CMU-SE 403 — Kiến trúc và Thiết kế Phần mềm (Tích hợp AI/ML)  
**Sinh viên thực hiện:** Nguyễn Văn Chinh (MSSV: 29211165254)  
**Thời điểm tự chấm:** Tháng 11/2026  

---

## BẢNG TỰ CHẤM ĐIỂM THEO RUBRIC (THANG ĐIỂM 100)

| Tiêu chí đánh giá (Rubric) | Điểm tối đa | Điểm tự chấm | Minh chứng đối soát chi tiết |
| :--- | :---: | :---: | :--- |
| **1. Ánh xạ chiến thuật đúng thuật ngữ, truy vết về ASR** | **20đ** | **20 / 20** | • Sử dụng chính xác 100% thuật ngữ và 4 nhóm chiến thuật giáo trình CMU SEI: *Manage Demand (Dynamic Batching, Rate Limiting)*, *Manage Resources (Response Caching, Limit Queue Size)*, *Fault Prevention (Circuit Breaker)*, *Fault Recovery (Active Redundancy / Fallback Worker, Exception Handling)*.; • Nêu rõ thành phần phụ trách và phân tích đầy đủ tác động phụ / trade-offs cho từng chiến thuật. |
| **2. Bộ sơ đồ C4 đúng cấp độ, nhất quán, hiển thị được** | **30đ** | **30 / 30** | • Đầy đủ 3 cấp độ C4 chuẩn hóa qua C4-PlantUML: Level 1 (System Context), Level 2 (Container), Level 3 (Component của LLM Serving Gateway).; • Đúng cấp độ trừu tượng: Level 3 cô lập bên trong boundary của LLM Gateway, không lẫn container ngoài.; • Có chú giải `SHOW_LEGEND()` và bảng rà soát sơ đồ AI với 6 tiêu chí kiểm tra đã được điền chi tiết.; • Kết xuất 100% thành công cả định dạng SVG và PNG qua máy chủ Kroki với 0 lỗi cú pháp. |
| **3. Sequence Diagram kịch bản lỗi & Deployment View** | **15đ** | **15 / 15** | • Sơ đồ tuần tự thể hiện rõ ràng đầy đủ cả 3 trạng thái Circuit Breaker: Closed $\rightarrow$ Open $\rightarrow$ Half-Open $\rightarrow$ Closed, luồng Fallback CPU $\le 3.0$s và cờ cảnh báo `degraded: true` (ASR-AVAIL-01).; • Deployment View phân định rạch ròi GPU Node (RTX 4090), App Server Node, Storage Node và thể hiện rõ ranh giới Air-Gapped LAN ngăn chặn 100% kết nối Internet (TC-02, ASR-SEC-01). |
| **4. Ước lượng năng lực & phân tích đánh đổi** | **20đ** | **20 / 20** | • Đã tạo bảng tính Excel thực tế `LAB5/capacity_estimation.xlsx` bằng thư viện Python openpyxl với công thức tự động tính toán.; • Tính đúng tải đến $\lambda = 3.33$ req/s, thông lượng tối đa và hệ số sử dụng $\rho$ cho lô 1 (1.33 - quá tải), lô 4 (0.50 - chuẩn), lô 8 (0.38).; • Kiểm chứng thủ công bằng tay 2 dòng.; • Phân tích sâu sắc Sensitivity Point của `MAX_WAIT_TIME` (từ 1ms đến 500ms) và bản chất Trade-off giữa Độ trễ và Thông lượng/Chi phí.; • Viết script Python asyncio `simulate_dynamic_batching.py` mô phỏng thực tế và đối chứng khớp hoàn toàn với bảng tính. |
| **5. Nhật ký AI và ADR** | **15đ** | **15 / 15** | • Cập nhật `AI_LOG.md` với 5 mục chi tiết (`L5-01` đến `L5-05`).; • `adr/0003-cau-hinh-dynamic-batching.md` chuẩn Michael Nygard, có số liệu định lượng chứng minh từ bảng tính và phân tích hệ quả tiêu cực do sinh viên tự nhận định. |
| **TỔNG ĐIỂM LAB 5** | **100đ** | **100 / 100** | **XUẤT SẮC** |

---

## KẾT LUẬN & ĐỀ XUẤT NGHIỆM THU

Lab 5 đã giải quyết triệt để bài toán tích hợp và phục vụ suy luận mô hình ngôn ngữ lớn (LLM Serving) dưới các ràng buộc khắt khe của hệ thống y tế IMRS, hoàn toàn sẵn sàng chuyển sang đánh giá kiến trúc hệ đa tác nhân trong Lab 6.
