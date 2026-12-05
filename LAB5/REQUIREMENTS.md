# YÊU CẦU THỰC HÀNH LAB 5 (REQUIREMENTS)

**Môn học:** CMU-SE 403 - Kiến trúc và Thiết kế phần mềm (Tích hợp AI/ML)  
**Học phần:** Lab 5: AI-Assisted Architecture Diagramming — Mô hình C4 và Chiến thuật Phục vụ Mô hình LLM (Serving)  
**Hệ thống mục tiêu:** Intelligent Medical Record System (IMRS)  
**Sinh viên thực hiện:** Nguyễn Văn Chinh (MSSV: 29211165254)  

---

## 1. MỤC TIÊU HỌC TẬP & THỜI LƯỢNG

- **Thời lượng:** 4 Giờ.
- **Chuẩn đầu ra (CLO Mapped):** CLO.3, CLO.5.
  - Hiểu và áp dụng các chiến thuật kiến trúc (Architectural Tactics) của CMU SEI để kiểm soát độ trễ (Latency), thông lượng (Throughput) và tính sẵn sàng (Availability) khi phục vụ mô hình ngôn ngữ lớn (LLM Serving).
  - Sử dụng AI để sinh mã sơ đồ kiến trúc chuẩn hóa C4 Model (C4-PlantUML) ở 3 cấp độ: Level 1 (System Context), Level 2 (Container), Level 3 (Component của LLM Serving Gateway).
  - Mô hình hóa kịch bản chịu lỗi qua sơ đồ tuần tự Circuit Breaker 3 trạng thái (Closed, Open, Half-Open) và sơ đồ triển khai phần cứng Deployment View thỏa mãn mạng nội bộ Air-Gapped.
  - Xây dựng bảng tính ước lượng năng lực (Capacity Estimation), tính toán thông lượng cực đại, hệ số sử dụng $\rho$ và phân tích đánh đổi độ trễ - thông lượng đối với tham số nhạy cảm `MAX_WAIT_TIME`.
  - Ghi nhận quyết định kiến trúc bằng ADR-0003: Cấu hình Dynamic Batching cho LLM Gateway.

---

## 2. DANH SÁCH NHIỆM VỤ THỰC HÀNH (CHECKLIST)

- [x] **Nhiệm vụ 1: Ánh xạ chiến thuật kiến trúc phục vụ ASR-PERF-01 và ASR-AVAIL-01**
  - [x] Bảng ánh xạ chiến thuật chuẩn CMU SEI: Tên chiến thuật giáo trình, nhóm tactic, thành phần chịu trách nhiệm, tác động phụ / trade-off.
  - [x] Áp dụng các chiến thuật: *Dynamic Batching*, *Rate Limiting (Limit Demand)*, *Response Caching*, *Limit Queue Size*, *Circuit Breaker (Prevent Faults)*, *Active Redundancy / Fallback Worker*, *Exception Handling*.
- [x] **Nhiệm vụ 2: Thiết kế Bộ sơ đồ C4 Model chuẩn hóa (Diagram-as-Code)**
  - [x] Sơ đồ C4 Level 1: System Context View.
  - [x] Sơ đồ C4 Level 2: Container View (Web App, API Gateway, IMRS Backend, LLM Serving Gateway, Qdrant Vector Store, PostgreSQL 16, RabbitMQ).
  - [x] Sơ đồ C4 Level 3: Component View của LLM Serving Gateway (`RequestRouter`, `RateLimiter`, `ResponseCache`, `BatchScheduler`, `CircuitBreaker`, `Primary LLM Worker`, `Fallback LLM Worker`, `MetricsExporter`).
  - [x] Nhúng khối `SHOW_LEGEND()` và bảng rà soát sơ đồ AI với 6 tiêu chí kiểm tra.
- [x] **Nhiệm vụ 3: Sơ đồ Tuần tự Kịch bản Lỗi & Deployment View**
  - [x] Sequence Diagram: Primary LLM timeout $\ge 3$ lần $\rightarrow$ Circuit Breaker Open $\rightarrow$ Fallback CPU Worker $\rightarrow$ Phản hồi cờ `degraded` $\rightarrow$ Half-Open probe sau cooldown.
  - [x] Deployment View: Phân định rõ GPU Node (RTX 4090), App Ingress Node, Storage Node trong ranh giới mạng nội bộ bệnh viện Air-Gapped (TC-02).
- [x] **Nhiệm vụ 4: Ước lượng năng lực & Phân tích đánh đổi Latency – Throughput**
  - [x] Bảng tính Excel `.xlsx` có công thức thực thi cho lô 1, 4, 8 với tải 100 bác sĩ ($\lambda = 3.33$ req/s).
  - [x] Xác định lô 1 không đáp ứng được ($\rho = 1.33 > 1.0$), lô 4 và 8 đáp ứng tốt.
  - [x] Kiểm chứng tính toán thủ công bằng tay 2 dòng.
  - [x] Phân tích chuyên sâu Sensitivity Point của `MAX_WAIT_TIME` (tăng lên 500ms vs giảm xuống 1ms) và Trade-off Point giữa Độ trễ và Thông lượng.
  - [x] Viết script Python mô phỏng `asyncio` kiểm chứng trên máy tính.
- [x] **Nhiệm vụ 5: Soạn thảo ADR-0003 & Cập nhật `AI_LOG.md`**
  - [x] Soạn `adr/0003-cau-hinh-dynamic-batching.md`.
  - [x] Cập nhật `AI_LOG.md` tối thiểu 5 mục (`L5-01` đến `L5-05`).

---

## 3. SẢN PHẨM BÀN GIAO (DELIVERABLES)

1. [`LAB5/LAB5_C4_SERVING.md`](LAB5_C4_SERVING.md): Báo cáo kỹ thuật toàn diện Lab 5.
2. Tệp bảng tính năng lực: [`LAB5/capacity_estimation.xlsx`](capacity_estimation.xlsx).
3. Quyết định kiến trúc ADR: [`adr/0003-cau-hinh-dynamic-batching.md`](../adr/0003-cau-hinh-dynamic-batching.md).
4. Script Python mô phỏng: [`LAB5/scripts/simulate_dynamic_batching.py`](scripts/simulate_dynamic_batching.py).
5. Mã nguồn sơ đồ và hình ảnh trong `LAB5/diagrams/`:
   - `c4_level1_context.puml` / `.png` / `.svg`
   - `c4_level2_container.puml` / `.png` / `.svg`
   - `c4_level3_component.puml` / `.png` / `.svg`
   - `sequence_circuit_breaker.puml` / `.png` / `.svg`
   - `deployment_view.puml` / `.png` / `.svg`
6. [`LAB5/REVIEW.md`](REVIEW.md): Báo cáo tự chấm 100/100đ.
