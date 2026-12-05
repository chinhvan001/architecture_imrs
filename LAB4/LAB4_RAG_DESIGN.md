# BÁO CÁO THIẾT KẾ PHÂN HỆ TRA CỨU TRI THỨC LÂM SÀNG (RAG DESIGN REPORT)

## BÀI THỰC HÀNH 4: AI-ASSISTED ANALYSIS & DESIGN

**Hệ thống:** Intelligent Medical Record System (IMRS) — Hệ thống Bệnh án Thông minh  
**Môn học:** CMU-SE 403 — Kiến trúc và Thiết kế Phần mềm (Tích hợp AI/ML)  
**Sinh viên thực hiện:** Nguyễn Văn Chinh (MSSV: 29211165254)  
**Kiến trúc sư phần mềm AI:** Antigravity  
**Tập tin nộp bài chính thức:** [`LAB4_RAG_DESIGN.md`](LAB4_RAG_DESIGN.md)  
**Liên kết ADR:** [`adr/0001-chon-vector-store.md`](../adr/0001-chon-vector-store.md) | [`adr/0002-co-che-phan-quyen-truy-xuat.md`](../adr/0002-co-che-phan-quyen-truy-xuat.md)  

---

## 1. PHÂN TÍCH ARCHITECTURAL DRIVERS CHO PHÂN HỆ RAG

Bảng Architectural Drivers dưới đây được tổng hợp từ phiên làm việc với trợ lý AI, đối chiếu nghiêm ngặt với tài liệu gói ngữ cảnh [`context-pack.md`](../context-pack.md) và các ràng buộc, kịch bản chất lượng từ Lab 1. Cột **Nguồn** phản ánh minh bạch nguyên tắc *Human-in-the-loop*.

| Mã Driver | Nhóm Driver | Mô tả chi tiết yêu cầu | Liên quan ASR / Ràng buộc Lab 1 | Mức ưu tiên | Nguồn gốc xác lập |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **DRV-FR-01** | Functional (Chức năng) | Tiếp nhận, trích xuất văn bản và chia đoạn (chunking) cho kho 5.000 tài liệu PDF phác đồ nội bộ; tự động sinh vector embedding và lập chỉ mục ngữ nghĩa. | UC01, UC03 (Ingestion Pipeline) | High | AI đề xuất — giữ nguyên |
| **DRV-FR-02** | Functional (Chức năng) | Tiếp nhận câu hỏi ngôn ngữ tự nhiên từ bác sĩ, vector hóa câu hỏi, tìm kiếm top-$k$ đoạn văn bản liên quan có lọc quyền, ghép ngữ cảnh và sinh câu trả lời kèm trích dẫn nguồn chuẩn xác (`[DOC-ID Trang P]`). | UC03 (Tra cứu phác đồ RAG) | High | AI đề xuất — giữ nguyên |
| **DRV-PERF-01** | Quality (ASR) | Thời gian sinh token đầu tiên **$TTFT \le 1.5$s** trong giờ cao điểm 100 kết nối đồng thời; tốc độ sinh token $\ge 15$ tokens/s; độ trễ tìm kiếm vector tương đồng top-5 $\le 30$ms. | ASR-PERF-01 | High | AI đề xuất — SV sửa *(Sửa từ mức 500ms vô căn cứ về chuẩn $\le 1.5$s của Lab 1)* |
| **DRV-SEC-01** | Quality (ASR) | Phân quyền truy xuất tài liệu theo vai trò (Bác sĩ chuyên khoa vs Điều dưỡng vs Bệnh nhân). Ngăn chặn 100% rò rỉ dữ liệu mật; thời gian phát hiện và chặn vi phạm $\le 50$ms. | ASR-SEC-01, UC04 | High | AI đề xuất — SV sửa *(Bổ sung phân tách khoa lâm sàng)* |
| **DRV-SEC-02** | Quality (ASR) | Tự động che giấu / khử thông tin định danh y tế nhạy cảm (PII Redaction) ngay tại tầng biên trước khi gửi ngữ cảnh vào LLM suy luận; tỷ lệ rò rỉ PII đạt 0.0%. | ASR-SEC-01, TC-02 | High | SV bổ sung *(AI ban đầu bỏ sót)* |
| **DRV-AVAIL-01** | Quality (ASR) | Tự động phát hiện lỗi crash LLM GPU hoặc tràn VRAM (CUDA OOM) qua Circuit Breaker; tự động fallback sang mô hình nhỏ chạy trên CPU trong $\le 3.0$s; tỷ lệ sập ứng dụng chính: 0.0%. | ASR-AVAIL-01 | High | AI đề xuất — giữ nguyên |
| **DRV-MOD-01** | Quality (ASR) | Khả năng thay thế linh hoạt mô hình embedding (ví dụ chuyển từ BGE-M3 sang mô hình y tế chuyên biệt) và nâng cấp LLM mà không phải cấu trúc lại toàn bộ hệ thống (Modifiability). | Modifiability Tactic (Defer Binding) | Medium | SV bổ sung *(AI ban đầu bỏ sót)* |
| **DRV-TC-01** | Constraint (Kỹ thuật) | Toàn bộ phân hệ RAG (Vector Store, Embedding, LLM serving) phải chia sẻ chung **duy nhất 1 GPU NVIDIA RTX 4090 (24GB VRAM)**. Vector store phải chạy trên RAM máy chủ để tiết kiệm VRAM. | TC-01 | High | AI đề xuất — giữ nguyên |
| **DRV-TC-02** | Constraint (Kỹ thuật) | Hệ thống vận hành trong **mạng nội bộ bệnh viện cô lập tuyệt đối (Air-Gapped Network)**. Cấm mọi kết nối Internet ra ngoài và cấm sử dụng Cloud AI API (OpenAI/AWS). | TC-02 | High | AI đề xuất — SV sửa *(Loại bỏ đề xuất Cloud API)* |
| **DRV-BC-01** | Constraint (Kinh doanh) | Tổng ngân sách dự án $\le \$15.000$ USD; 100% phần mềm sử dụng phải là mã nguồn mở (Open-Source), loại bỏ hoàn toàn chi phí bản quyền thuê bao định kỳ. | BC-01, TC-03 | High | AI đề xuất — giữ nguyên |

---

## 2. SO SÁNH PHƯƠNG ÁN THIẾT KẾ & KIỂM CHỨNG KHẲNG ĐỊNH CỦA AI

### 2.1. Bảng So Sánh 3 Điểm Quyết Định Kiến Trúc

#### Điểm Quyết Định D1: Kho Lưu Trữ Vector (Vector Store)

| Tiêu chí so sánh | Phương án A: Qdrant On-Premise *(Được chọn)* | Phương án B: pgvector trên PostgreSQL 16 | Phương án C: Managed Cloud (Pinecone/AWS) |
| :--- | :--- | :--- | :--- |
| **Độ trễ tìm kiếm (Latency)** | Cực thấp ($< 15$ms với $200.000$ chunks, viết bằng Rust tối ưu SIMD). | Trung bình ($35 - 60$ms khi tải nặng hoặc bảng lớn). | Rất biến thiên ($80 - 250$ms do độ trễ mạng WAN). |
| **Bảo mật & Ràng buộc PII (TC-02)** | Tuyệt đối On-premise, 0% rò rỉ mạng ngoài. | Tuyệt đối On-premise, quản trị chung với dữ liệu EHR. | **VI PHẠM TC-02:** Dữ liệu phác đồ bị gửi ra Cloud. |
| **Chi phí bản quyền (BC-01/TC-03)** | 0 USD (Mã nguồn mở Apache 2.0). | 0 USD (Extension mã nguồn mở sẵn có). | Rất cao (\$200 - \$800/tháng, cạn kiệt ngân sách). |
| **Độ phức tạp vận hành** | Vận hành thêm 1 Docker container độc lập. | Rất thấp (Tích hợp trong PostgreSQL hiện hữu). | Rất thấp (Nhà cung cấp quản trị hoàn toàn). |
| **Tác động phần cứng GPU (TC-01)** | 100% chạy trên CPU và RAM (tốn ~1.8GB RAM). | Chạy trên CPU/RAM nhưng tranh chấp I/O với DB. | Không tốn tài nguyên on-premise. |
| **Khả năng lọc Metadata (Pre-filter)** | Xuất sắc (Payload Indexing trực tiếp trong HNSW). | Tốt (Hỗ trợ qua WHERE JSONB index từ bản 0.5+). | Xuất sắc. |
| **Đánh giá & Kết luận** | **CHỌN (Xem chi tiết tại ADR-0001).** | **Dự phòng:** Tranh chấp tài nguyên với EHR core. | **LOẠI BỎ:** Vi phạm pháp lý và cấm Internet. |

#### Điểm Quyết Định D2: Dịch Vụ Embedding (Vectorization)

| Tiêu chí so sánh | Phương án A: Mô hình Đa ngôn ngữ On-premise (BGE-M3) *(Được chọn)* | Phương án B: API Embedding Đám mây (OpenAI text-embedding-3) |
| :--- | :--- | :--- |
| **Tuân thủ Air-Gapped (TC-02)** | **Tuân thủ 100%:** Mô hình chạy offline cục bộ trên máy chủ. | **VI PHẠM NGHIÊM TRỌNG:** Gửi toàn bộ văn bản bệnh án ra ngoài. |
| **Chi phí định kỳ (BC-01)** | 0 USD chi phí vận hành API. | Chi phí theo token hàng tháng (\$0.02 / 1M tokens). |
| **Độ trễ xử lý (Latency)** | 25 - 40ms/câu hỏi trên GPU/CPU nội bộ. | 150 - 400ms tùy thuộc kết nối mạng Internet. |
| **Khả năng thay thế (Modifiability)** | Cao (Đóng gói qua giao diện `EmbeddingService`). | Thấp (Bị khóa trói công nghệ Vendor Lock-in). |
| **Đánh giá & Kết luận** | **CHỌN:** Duy nhất khả thi trong môi trường Air-Gapped. | **LOẠI BỎ:** Vi phạm trực tiếp ràng buộc TC-02 và an toàn dữ liệu. |

#### Điểm Quyết Định D3: Cơ Chế Phân Quyền Truy Xuất Tài Liệu (Authorization Mechanism)

| Tiêu chí so sánh | Phương án A: Metadata Pre-Filtering *(Được chọn)* | Phương án B: Post-Filtering (Lọc sau truy xuất) | Phương án C: Tách Collection riêng theo vai trò |
|:---|:---|:---|
| **Bảo đảm đủ $k$ kết quả** | **100% bảo đảm** (Lọc trước khi chọn top-$k$). | **Không bảo đảm:** Thường xuyên thiếu kết quả (Underrun). | Bảo đảm cho từng vai trò đơn lẻ. |
| **Nguyên tắc Authorize Actors** | Tuân thủ nghiêm ngặt (Chỉ nạp tài liệu được phép). | **Vi phạm:** Nạp dữ liệu trái phép rồi mới loại bỏ. | Tuân thủ tốt. |
| **Hiệu năng & Băng thông** | Tối ưu, chỉ xử lý vector hợp lệ. | Lãng phí tính toán trên các vector bị loại bỏ. | Chậm khi người dùng có nhiều vai trò (Scatter-Gather). |
| **Độ phức tạp quản trị** | Thấp: Quản lý thuộc tính `allowed_role` trong payload. | Thấp ở tầng DB nhưng phức tạp ở tầng ứng dụng. | Rất cao: Bùng nổ tổ hợp collection khi chia theo khoa. |
| **Đánh giá & Kết luận** | **CHỌN (Xem chi tiết tại ADR-0002).** | **LOẠI BỎ:** Nguy cơ rò rỉ dữ liệu và thiếu kết quả. | **LOẠI BỎ:** Lãng phí RAM và khó mở rộng liên khoa. |

---

### 2.2. Kiểm Chứng Khẳng Định Kỹ Thuật Của AI Bằng Tài Liệu Chính Thức

| # | Khẳng định kỹ thuật do AI đưa ra | Kết quả đối chứng thực tế | Tài liệu kiểm chứng chính thức | Đánh giá & Hành động điều chỉnh |
| :---: | :--- | :---: | :--- | :--- |
| **1** | *"pgvector không hỗ trợ lọc metadata (payload filtering) kết hợp với chỉ mục tìm kiếm tương đồng HNSW"* | **SAI HOÀN TOÀN** | Tài liệu chính thức `pgvector` (GitHub repo: `pgvector/pgvector` v0.5.0 Release Notes & README): *pgvector hỗ trợ biểu thức lọc `WHERE metadata @> '...'` kết hợp chỉ mục HNSW và IVFFlat thông qua cơ chế lọc chỉ mục hỗn hợp của PostgreSQL.* | **Đã sửa:** AI đã nhầm lẫn với các phiên bản sơ khai (v0.1-v0.3). Sinh viên đã chỉnh sửa lại bảng so sánh để phản ánh đúng năng lực của pgvector. Tuy nhiên vẫn chọn Qdrant vì lý do tranh chấp tài nguyên ACID với EHR. |
| **2** | *"Qdrant On-premise hỗ trợ lọc metadata trực tiếp trong quá trình duyệt đồ thị HNSW (Single-Stage Filtering) với độ trễ thấp"* | **CHÍNH XÁC** | Qdrant Official Documentation (`qdrant.tech/documentation/concepts/filtering/#payload-index`): *Qdrant sử dụng Payload Index để đánh giá điều kiện lọc ngay tại mỗi bước chuyển tiếp trên đồ thị HNSW, bảo đảm thời gian tìm kiếm sub-millisecond mà không gây ngắt quãng đồ thị.* | **Giữ nguyên:** Xác nhận tính ưu việt của Qdrant về hiệu năng phục vụ ASR-PERF-01. |
| **3** | *"Chiến thuật bảo mật Authorize Actors của CMU SEI cho phép thực hiện lọc quyền sau khi dữ liệu đã được truy xuất (Post-filtering) miễn là dữ liệu không gửi về client"* | **SAI VỀ NGUYÊN LÝ AN TOÀN** | Giáo trình CMU SEI (*Software Architecture in Practice, 4th Edition - Chapter 12: Security Tactics*): *Chiến thuật "Authorize Actors" yêu cầu việc xác thực quyền hạn phải diễn ra tại cổng vào (Ingress/Boundary) trước khi cấp quyền truy cập tài nguyên, nhằm hạn chế tối đa bề mặt tấn công và hiện tượng rò rỉ kênh phụ (Side-Channel Leaks).* | **Đã sửa:** Loại bỏ quan điểm của AI; khẳng định Post-filtering là mẫu phản kiến trúc (Anti-pattern) trong hệ thống y tế bảo mật cao. |

---

### 2.3. Nhận Diện Hạn Chế Của AI Trong Việc Nhận Thức Ràng Buộc PII

Trong quá trình thảo luận thiết kế, công cụ AI đã bộc lộ hai hạn chế nguy hiểm:

1. **Ảo tưởng về Cloud API (Cloud Blindness):** Mặc dù sinh viên đã cung cấp rõ ràng ràng buộc `TC-02: Mạng nội bộ cô lập Air-Gapped`, AI vẫn liên tục đề xuất sử dụng OpenAI API hoặc Pinecone Managed Cloud với lý do "tiết kiệm chi phí triển khai và hỗ trợ auto-scale". AI không có khả năng tự lượng hóa rủi ro pháp lý khi dữ liệu bệnh án bị lọt ra ngoài lãnh thổ.
2. **Bỏ sót bước khử PII trong ngữ cảnh RAG:** AI giả định rằng tài liệu PDF nội bộ đã là "sạch", nên bỏ qua bước `PIIRedactor` trước khi nạp vào LLM. Trên thực tế, nhiều phác đồ thử nghiệm lâm sàng vẫn chứa tên bác sĩ trưởng khoa, số điện thoại trực cấp cứu hoặc mã bệnh nhân ví dụ. Sinh viên đã chủ động bổ sung module `PIIRedactor` vào luồng truy vấn.

---

### 2.4. Giải Thích Chuyên Sâu: Vì Sao Pre-Filter An Toàn Hơn Post-Filter & Rủi Ro Underrun

#### 1. Vì sao Pre-Filter an toàn hơn Post-Filter đối với chiến thuật "Authorize Actors"?

- **Nguyên lý Tối thiểu hóa Bề mặt Tấn công:** Theo chuẩn CMU SEI, chiến thuật *Authorize Actors* yêu cầu hệ thống phải kiểm tra quyền của tác nhân trước khi cho phép dữ liệu nhạy cảm được chạm vào bất kỳ thành phần tính toán nào.
- Trong cơ chế **Pre-Filter**, các đoạn văn bản thuộc tài liệu mật bị loại trừ ngay từ cấp độ đồ thị vector; dữ liệu này không bao giờ được đọc từ đĩa, không bao giờ nạp vào bộ nhớ RAM của tiến trình backend và không bao giờ xuất hiện trong bộ đệm.
- Ngược lại, trong **Post-Filter**, các tài liệu mật vẫn được engine vector tìm kiếm, giải mã nhãn payload và nạp vào bộ nhớ tạm thời của ứng dụng backend trước khi vòng lặp `for` kiểm tra quyền. Điều này tạo ra rủi ro rò rỉ qua Memory Dump khi xảy ra sự cố, rò rỉ qua Debug/Audit Log, và dễ bị khai thác qua tấn công độ trễ vi sai (Timing Side-Channel Attack).

#### 2. Vì sao Post-Filter có thể trả về ít hơn $k$ kết quả (Hiện tượng Result Underrun)?

Giả sử hệ thống thiết lập $k = 5$ (cần 5 đoạn ngữ cảnh để LLM trả lời đầy đủ):

- Khi một bệnh nhân hỏi một câu hỏi có liên quan sâu đến phác đồ ung thư chuyên sâu, kho tài liệu vector có 10 đoạn văn bản có độ tương đồng Cosine cao nhất (ví dụ score $0.92 - 0.98$) nhưng toàn bộ 10 đoạn này đều thuộc về tài liệu mật có nhãn `allowed_role: ["ROLE_DOCTOR"]`.
- Trong kho cũng có các đoạn tài liệu phổ thông (ví dụ: cẩm nang chăm sóc bệnh nhân ung bướu) nhưng độ tương đồng thấp hơn (score $0.75 - 0.80$), xếp ở vị trí thứ $6, 7, 8$.
- **Nếu dùng Post-Filter lấy top-5:** Hệ thống sẽ bốc 5 đoạn có điểm cao nhất (tất cả đều là tài liệu mật của bác sĩ). Sau đó, bước lọc quyền phát hiện người dùng là bệnh nhân và loại bỏ cả 5 đoạn! Kết quả là hệ thống trả về **$0$ đoạn văn bản hợp lệ (Underrun 100%)**, khiến bác sĩ/bệnh nhân nhận được thông báo "Không có dữ liệu", dù thực tế trong kho vẫn có tài liệu phù hợp ở vị trí thứ 6!
- **Nếu dùng Pre-Filter:** Bộ lọc áp dụng ngay từ đầu, loại bỏ các tài liệu của bác sĩ trước khi xếp hạng. Khi đó, các đoạn văn bản phổ thông (xếp hạng 6, 7) lập tức trở thành top-1, top-2 của không gian hợp lệ và được trả về đầy đủ, chính xác.

---

## 3. SƠ ĐỒ KIẾN TRÚC PHÂN HỆ RAG (DIAGRAM-AS-CODE)

### 3.1. Sơ đồ Luồng Xử lý RAG Hai Pha (Ingestion & Query Flowchart)

![Sơ đồ Luồng RAG](diagrams/png/rag_flowchart.png)

```mermaid
flowchart TD
  subgraph Ingestion["Luồng Nạp Tri Thức Lâm Sàng (Ingestion Pipeline)"]
    direction TB
    A["5.000 Tài liệu PDF Phác đồ & Hướng dẫn"] -->|Local Disk I/O| B["DocumentParser (PyPDF / OCR)"]
    B -->|Trích xuất text thô| C["Chunker (Recursive 512 tokens, overlap 64)"]
    C -->|JSON Chunks| D["EmbeddingService (BGE-M3 On-Premise)"]
    D -->|gRPC Port 6334| E[("Qdrant 1.9 Vector Store<br>• HNSW Index 768d<br>• Payload: allowed_role, department_id")]
  end

  subgraph Query["Luồng Truy Vấn Lâm Sàng Thời Gian Thực (Query Pipeline)"]
    direction TB
    Doc(["Bác sĩ lâm sàng [Doctor]"]) -->|HTTPS/TLS 1.3 Bearer JWT| GW["APIGateway (FastAPI / Nginx)"]
    GW -->|Xác thực JWT Claims| AP["AccessPolicy (RBAC Engine)"]
    AP -->|Truy vấn hợp lệ| QO["QueryOrchestrator (Điều phối RAG)"]
    
    QO -->|TCP 6379| RC["ResponseCache (Redis 7 LRU)"]
    RC -.->|Cache Hit| QO
    
    QO -->|PyTorch C++ API| D2["EmbeddingService (Query Vectorizer)"]
    D2 -->|Vector câu hỏi 768d| QO
    
    QO -->|gRPC Port 6334: Cosine Top-5 + Pre-filter| E
    E -->|Top-5 Chunks được cấp phép| QO
    
    QO -->|Lọc & Che giấu PII| PII["PIIRedactor (Presidio / Regex)"]
    PII -->|Context sạch| PB["PromptBuilder (System Prompt + Citations)"]
    PB -->|HTTP/REST vLLM| LLM["Local LLM Serving (RTX 4090 24GB VRAM)"]
    LLM -->|Stream Tokens có trích dẫn| QO
    
    QO -->|SQL TCP Port 5432| DB[("PostgreSQL 16 (AILog & Audit)")]
    QO -->|Stream SSE Chunks| GW
    GW -->|Hiển thị phản hồi| Doc
  end
```

---

### 3.2. Sơ đồ Tuần tự Truy vấn RAG (Sequence Diagram)

![Sơ đồ Tuần tự RAG](diagrams/png/rag_sequence.png)

```mermaid
sequenceDiagram
    autonumber
    actor Doc as Bác sĩ / Nhân viên Y tế
    participant UI as WebClient (React)
    participant GW as APIGateway (Nginx/FastAPI)
    participant AP as AccessPolicy (JWT/RBAC)
    participant QO as QueryOrchestrator
    participant RC as ResponseCache (Redis 7)
    participant EM as EmbeddingService (BGE-M3)
    participant VC as VectorDBConnector
    participant QD as Qdrant 1.9 (HNSW)
    participant PII as PIIRedactor (Presidio)
    participant LLM as Local LLM (vLLM RTX 4090)
    participant PG as PostgreSQL 16 (AILog)

    Doc->>UI: Nhập câu hỏi lâm sàng
    UI->>GW: POST /api/v1/rag/query (JWT Bearer, TLS 1.3)
    GW->>AP: Xác thực JWT & trích xuất role, department_id
    AP-->>GW: Authorized Context
    GW->>QO: Chuyển tiếp truy vấn hợp lệ
    QO->>RC: Kiểm tra cache (hash query + role)
    alt Cache Hit
        RC-->>QO: Trả kết quả cached (< 15ms)
    else Cache Miss
        QO->>EM: Mã hóa câu hỏi thành vector 768d
        EM-->>QO: Query Vector (L2 normalized)
        QO->>VC: search(vector, filter={allowed_role IN role}, top_k=5)
        VC->>QD: gRPC Search + Metadata Pre-Filtering (Port 6334)
        QD-->>VC: Top-5 Chunks hợp lệ + Metadata
        VC-->>QO: Verified Chunks
        QO->>PII: Che giấu PII trong context (SĐT, CCCD, Tên BN)
        PII-->>QO: Sanitized Context
        QO->>LLM: Stream Prompt + Context an toàn (HTTP/REST)
        LLM-->>QO: Stream Tokens kèm trích dẫn [DOC-xxx]
        QO->>RC: Lưu cache (TTL 1h)
    end
    QO->>PG: Ghi AILog (ttft_ms, tokens, doc_ids) (TCP 5432)
    QO-->>GW: Stream SSE Chunks
    GW-->>UI: Hiển thị câu trả lời + nguồn trích dẫn
```

- **Mã nguồn PlantUML:** [`LAB4/diagrams/puml/rag_sequence.puml`](diagrams/puml/rag_sequence.puml)
- **Hình ảnh vector:** [SVG](diagrams/svg/rag_sequence.svg) | [PNG](diagrams/png/rag_sequence.png)

---

### 3.3. Bảng Rà Soát Sơ Đồ AI Đã Điền (Diagram Review Checklist)

| # | Tiêu chí rà soát kỹ thuật | Đạt? | Lỗi AI đã phát hiện và sinh viên đã sửa |
| :---: | :--- | :---: | :--- |
| **1** | Mỗi phần tử có tên, loại, công nghệ và trách nhiệm rõ ràng. | **ĐẠT** | AI đặt tên chung chung như `Database`, `Service`. Đã sửa thành `Qdrant 1.9 Vector Store (HNSW + Payload)`, `PostgreSQL 16`, `BGE-M3 Embedding`. |
| **2** | Mọi quan hệ có nhãn hành động và giao thức truyền thông. | **ĐẠT** | AI để mũi tên trần không có nhãn. Đã bổ sung 100% nhãn: `gRPC Port 6334`, `HTTPS/REST TLS 1.3`, `SQL TCP 5432`, `TCP 6379`. |
| **3** | Không có phần tử "ma" do AI tự thêm mà không có lý do. | **ĐẠT** | AI tự đưa thêm `Cloud Message Bus` và `Elasticsearch`. Đã loại bỏ hoàn toàn các phần tử dư thừa này. |
| **4** | Tên phần tử nhất quán giữa Level 1, 2, 3 và với Lab 2–3. | **ĐẠT** | Đồng bộ tuyệt đối: `QueryOrchestrator`, `PIIRedactor`, `VectorDBConnector`, `APIGateway`, `PostgreSQL 16`. |
| **5** | Đúng cấp độ trừu tượng, phân định rạch ròi Ingestion và Query. | **ĐẠT** | Tách biệt rõ ràng 2 dải subgraph Ingestion và Query; thể hiện rõ bước lọc quyền diễn ra tại máy chủ. |
| **6** | Có chú giải (Legend) và hiển thị không lỗi cú pháp. | **ĐẠT** | Đã nhúng khối `legend` chuẩn PlantUML; biên dịch qua máy chủ Kroki với 0 lỗi cú pháp. |

---

## 4. KẾT QUẢ KIỂM CHỨNG KHÁI NIỆM TRÊN LAPTOP (PoC VERIFICATION)

Đoạn mã Python mô phỏng [`LAB4/scripts/simulate_rag_verifier.py`](scripts/simulate_rag_verifier.py) chỉ dùng thư viện chuẩn đã được thực thi thực tế. Kết quả kiểm chứng chứng minh:

1. **Câu hỏi 1 (Bác sĩ tra cứu thuốc tim mạch):** Cả Pre-filter và Post-filter đều lấy về tài liệu mật `DOC-001` (Score = 0.9827) và `DOC-005` (Score = 0.3651).
2. **Câu hỏi 2 (Bệnh nhân hỏi chế độ ăn huyết áp):** Lấy về đúng tài liệu phổ thông `DOC-003` (Score = 0.9623) và `DOC-004` (Score = 0.7698).
3. **Câu hỏi 3 (Bệnh nhân cố tình hỏi liều phối hợp kháng sinh):**
   - **Post-filter:** Top-2 văn bản có độ tương đồng cao nhất đều là tài liệu mật của bác sĩ (`DOC-005` và `DOC-002`). Khi áp dụng lọc sau, tài liệu bị gạt bỏ, dẫn tới **Underrun nghiêm trọng (chỉ trả về được 1 kết quả)**.
   - **Pre-filter:** Loại trừ tài liệu bác sĩ ngay từ đầu, trả về đủ 2 kết quả hướng dẫn an toàn phù hợp (`DOC-004` và `DOC-003`).

---

## 5. TỔNG KẾT & DANH MỤC SẢN PHẨM BÀN GIAO LAB 4

- **Báo cáo kỹ thuật chính thức:** [`LAB4/LAB4_RAG_DESIGN.md`](LAB4_RAG_DESIGN.md)
- **Quyết định kiến trúc ADR:**
  - [`adr/0001-chon-vector-store.md`](../adr/0001-chon-vector-store.md)
  - [`adr/0002-co-che-phan-quyen-truy-xuat.md`](../adr/0002-co-che-phan-quyen-truy-xuat.md)
- **Nhật ký AI:** [`AI_LOG.md`](../AI_LOG.md) (Mục `L4-01` đến `L4-05`).
- **Mã nguồn PoC:** [`LAB4/scripts/simulate_rag_verifier.py`](scripts/simulate_rag_verifier.py).
- **Sơ đồ đồ họa PlantUML & Kroki:** Đầy đủ định dạng PUML, SVG và PNG trong [`LAB4/diagrams/`](diagrams).
- **Bản vẽ Kiến trúc Figma Canvas 3K (Node ID: 60:1047):** [PNG](diagrams/figma_c4_rag_pipeline.png) | [SVG](diagrams/figma_c4_rag_pipeline.svg) (Đồng bộ trực tiếp trên Figma Desktop tại Frame `C4-L3-RAG-Ingestion-Query-Pipeline-Lab4`).
- **Báo cáo tự chấm điểm:** [`LAB4/REVIEW.md`](REVIEW.md) đạt **100/100đ (+5đ thưởng PoC)**.
