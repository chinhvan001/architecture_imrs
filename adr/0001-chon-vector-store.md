# ADR-0001: Lựa Chọn Kho Lưu Trữ Vector (Vector Store) Cho Phân Hệ RAG

**Dự án:** Intelligent Medical Record System (IMRS)  
**Tác giả:** Nguyễn Văn Chinh (MSSV: 29211165254)  
**Kiến trúc sư phần mềm AI:** Antigravity  

---

## Status

**Accepted** (2026-11-14)

---

## Context (Bối cảnh và Động lực Kiến trúc)

Phân hệ "Trợ lý tra cứu phác đồ điều trị" trong hệ thống IMRS yêu cầu lập chỉ mục ngữ nghĩa và tìm kiếm tương đồng trên kho tri thức lâm sàng gồm khoảng **5.000 tài liệu PDF nội bộ** (tương đương khoảng $150.000 - 200.000$ đoạn văn bản sau khi chunking).

Kiến trúc vector store chịu sự chi phối ngặt nghèo của các động lực kiến trúc:

1. **Ràng buộc Mạng nội bộ cô lập (TC-02):** Cấm hoàn toàn mọi kết nối ra ngoài Internet. Toàn bộ dữ liệu bệnh án và phác đồ điều trị phải được lưu trữ và truy vấn On-Premise 100%.
2. **Ràng buộc Phần cứng hữu hạn (TC-01):** Hệ thống chỉ có duy nhất 1 card GPU NVIDIA GeForce RTX 4090 (24GB VRAM). GPU này phải ưu tiên tuyệt đối cho các tác vụ suy luận AI (Whisper STT, LLM Generation, Embedding). Kho lưu trữ vector bắt buộc phải chạy tối ưu trên CPU và RAM của máy chủ lưu trữ (Host RAM), không được chiếm dụng bộ nhớ GPU VRAM quý giá.
3. **Ràng buộc Chi phí & Bản quyền (BC-01 & TC-03):** Ngân sách toàn dự án $\le \$15.000$ USD; 100% phần mềm sử dụng phải là mã nguồn mở (Open-Source), không phát sinh phí thuê bao dịch vụ hàng tháng.
4. **Kịch bản Thuộc tính Chất lượng (ASR-PERF-01 & ASR-SEC-01):** Thời gian tìm kiếm tương đồng vector top-$k$ ($k=5$) phải đạt $\le 30$ms để bảo đảm tổng thời gian sinh token đầu tiên $TTFT \le 1.5$s; đồng thời hỗ trợ lọc metadata phân quyền truy cập tức thì (Payload Filtering).

---

## Decision (Quyết định Kiến trúc)

Chúng tôi quyết định lựa chọn **Qdrant (phiên bản 1.9+, On-Premise)** làm kho lưu trữ vector (Dedicated Vector Database) chính thức cho phân hệ RAG của hệ thống IMRS.

Qdrant được triển khai dưới dạng dịch vụ On-Premise độc lập (Docker container hoặc native binary trên máy chủ Linux nội bộ), giao tiếp với `QueryOrchestrator` và luồng Ingestion thông qua thành phần trung gian chuẩn hóa `VectorDBConnector` (đã được định nghĩa trong kiến trúc phân tầng Lab 2) qua giao thức **gRPC trên cổng nội bộ 6334**.

Cấu hình lưu trữ được chốt như sau:

- **Thuật toán chỉ mục:** HNSW (Hierarchical Navigable Small World) tối ưu hóa trên CPU máy chủ.
- **Không gian khoảng cách (Distance Metric):** Cosine Similarity.
- **Chỉ mục Payload (Metadata Index):** Đánh chỉ mục trường `allowed_role` (keyword) và `department_id` (keyword) để hỗ trợ Pre-filtering phân quyền siêu tốc.
- **Cơ chế lưu trữ:** In-memory vector với mmap (Memory-Mapped Files) trên ổ cứng SSD NVMe để kiểm soát chặt chẽ dung lượng RAM.

---

## Alternatives Considered (Các Phương Án Đã Xem Xét & Lý Do Loại Bỏ)

### Phương án 1: pgvector mở rộng trên PostgreSQL 16 sẵn có

- **Mô tả:** Cài đặt extension `pgvector` trực tiếp lên cụm CSDL PostgreSQL 16 hiện có của IMRS để lưu trữ cả dữ liệu quan hệ (bệnh án, nhật ký) và vector embedding trong cùng một cơ sở dữ liệu.
- **Lý do loại bỏ:**
  - *Tranh chấp tài nguyên (Resource Contention):* PostgreSQL 16 đang phải gánh toàn bộ tải giao dịch ACID ghi bệnh án (`MedicalRecord`), cập nhật trạng thái tác vụ Whisper (`TranscriptionTask`), và ghi nhật ký kiểm toán an ninh dồn dập (`AILog`). Việc thực hiện các truy vấn vector HNSW/IVFFlat nặng tính toán trên cùng một engine sẽ gây tranh chấp CPU, khóa bảng (table bloat) và làm giảm hiệu năng chung của hệ thống cốt lõi.
  - *Hiệu năng lập chỉ mục & truy vấn:* Mặc dù `pgvector 0.5+` đã hỗ trợ HNSW, tốc độ tìm kiếm kèm lọc metadata phức tạp vẫn chậm hơn 2 đến 3 lần so với engine chuyên dụng viết bằng Rust như Qdrant trong các kịch bản concurrent queries.
  - *Tách biệt quan tâm (Separation of Concerns):* Việc gộp chung khiến quy trình backup, snapshot và mở rộng quy mô (scale-out) sau này của kho tri thức vector bị trói chặt vào cơ sở dữ liệu bệnh viện.

### Phương án 2: Dịch vụ Vector Database Đám mây được quản lý (Managed Cloud: Pinecone, AWS OpenSearch, Weaviate Cloud)

- **Mô tả:** Sử dụng API dịch vụ vector trên đám mây công cộng.
- **Lý do loại bỏ:**
  - **VI PHẠM TRỰC TIẾP RÀNG BUỘC PHÁP LÝ & AN TOÀN (TC-02):** Dữ liệu phác đồ và tài liệu y tế nội bộ không được phép truyền ra ngoài mạng Internet. Mạng bệnh viện là Air-Gapped, mọi lệnh gọi outbound ra API đám mây đều bị tường lửa phần cứng chặn đứng 100%.
  - **VI PHẠM RÀNG BUỘC KINH DOANH (BC-01):** Chi phí thuê bao dịch vụ đám mây định kỳ hàng tháng sẽ làm cạn kiệt ngân sách cố định $15.000 USD trong vòng đời vận hành.

---

## Consequences (Hệ Quả Kiến Trúc & Đánh Đổi)

### Hệ quả tích cực (Positive Consequences)

1. **Hiệu năng vượt trội (ASR-PERF-01):** Qdrant được phát triển bằng ngôn ngữ Rust, tối ưu tập lệnh SIMD/AVX-512 trên CPU máy chủ. Độ trễ tìm kiếm top-$k$ đạt $< 15$ms với kho $200.000$ vector, tạo dư địa lớn để thỏa mãn $TTFT \le 1.5$s.
2. **Khả năng lọc Metadata siêu tốc (Pre-filtering):** Qdrant tích hợp bộ lọc metadata trực tiếp vào quá trình duyệt đồ thị HNSW, bảo đảm luôn trả về đủ $k$ đoạn văn bản hợp lệ theo quyền bác sĩ mà không bị suy giảm độ chính xác.
3. **Độc lập và bảo toàn GPU VRAM (TC-01):** Qdrant chạy hoàn toàn trên RAM máy chủ (ước tính tiêu thụ khoảng 1.8 GB RAM cho 200.000 vector 768 chiều), giải phóng 100% 24GB VRAM GPU RTX 4090 cho mô hình LLM và Whisper.
4. **Tuân thủ tuyệt đối quy định bảo mật (TC-02, ASR-SEC-01):** Dữ liệu vector và payload metadata nằm hoàn toàn trong phân vùng máy chủ On-Premise, không có nguy cơ rò rỉ ra Internet.

### Hệ quả tiêu cực & Rủi ro kiến trúc (Negative Consequences - Tự phân tích)

1. **Tăng độ phức tạp vận hành hạ tầng (Operational Overhead):** Đội ngũ IT bệnh viện phải quản lý, giám sát và sao lưu thêm một dịch vụ phần mềm độc lập bên cạnh PostgreSQL 16.
2. **Chi phí bộ nhớ RAM tĩnh:** Bộ chỉ mục HNSW yêu cầu nạp toàn bộ cấu trúc đồ thị vào bộ nhớ vật lý. Cần cấp phát tối thiểu 4GB RAM chuyên dụng cho Qdrant container để tránh tình trạng crash do Out-Of-Memory ở tầng hệ điều hành Linux.
3. **Tính nhất quán dữ liệu (Data Consistency Lag):** Khi một tài liệu PDF bị thu hồi hoặc cập nhật quyền hạn trong PostgreSQL, cần có cơ chế đồng bộ hóa bất đồng bộ sang Qdrant để xóa/cập nhật payload tương ứng.

### Việc cần làm tiếp theo (Follow-ups & Mitigations)

- Thiết lập kịch bản snapshot tự động hàng ngày cho thư mục `/qdrant/storage` lưu trữ vào máy chủ sao lưu NAS nội bộ.
- Xây dựng giao tiếp `VectorDBConnector` trong mã nguồn tuân thủ nghiêm ngặt giao diện trừu tượng, cho phép chuyển đổi sang CSDL vector khác trong tương lai (Modifiability) mà không ảnh hưởng tới `QueryOrchestrator`.
- Cấu hình ngưỡng cảnh báo dung lượng RAM trên hệ thống giám sát Prometheus khi Qdrant chạm mức 80% RAM định mức.
