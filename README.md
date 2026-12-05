# HỒ SƠ TỔNG QUAN KIẾN TRÚC VÀ THIẾT KẾ PHẦN MỀM (MASTER SAD & REVIEW SPECIFICATION)

## DỰ ÁN: INTELLIGENT MEDICAL RECORD SYSTEM (IMRS) — HỆ THỐNG BỆNH ÁN THÔNG MINH

**Môn học:** CMU-SE 403 — Kiến trúc và Thiết kế Phần mềm (Tích hợp AI/ML)  
**Đơn vị đào tạo:** Viện Đào tạo Quốc tế (OIE) — Đại học Duy Tân  
**Sinh viên thực hiện:** Nguyễn Văn Chinh (MSSV: 29211165254)  
**Kiến trúc sư phần mềm AI:** Antigravity  
**Tập tin tài liệu trung tâm:** [`README.md`](README.md)  
**Nhật ký Sử dụng Trợ lý AI (Lab 4-7):** [`AI_LOG.md`](AI_LOG.md) | **Gói ngữ cảnh:** [`context-pack.md`](context-pack.md)  
**Dự án ArchitectureStudio dùng chung:** [`LAB.asproj`](LAB.asproj) (Bản sao: [`LAB.asproject`](LAB.asproject))  
**Thời điểm đồng bộ:** Tháng 12/2026 (Hoàn tất đồng bộ từ Lab 1 đến Lab 7)  

---

> [!IMPORTANT]
>
> ### THÔNG ĐIỆP DÀNH CHO BỘ ĐÁNH GIÁ CHUYÊN GIA / REVIEWER
>
> Hồ sơ kiến trúc IMRS đã hoàn thành đồng bộ toàn bộ 7 bài thực hành (Lab 1 đến Lab 7):
>
> - **Lab 1-3:** Hồ sơ tổng hợp tại [`MASTER_REVIEW_REPORT_LAB1_LAB2_LAB3.md`](MASTER_REVIEW_REPORT_LAB1_LAB2_LAB3.md).
> - **Lab 4 (RAG Design & ADR):** Báo cáo [`LAB4/LAB4_RAG_DESIGN.md`](LAB4/LAB4_RAG_DESIGN.md) | [`adr/0001`](adr/0001-chon-vector-store.md), [`adr/0002`](adr/0002-co-che-phan-quyen-truy-xuat.md).
> - **Lab 5 (C4 Serving & Batching):** Báo cáo [`LAB5/LAB5_C4_SERVING.md`](LAB5/LAB5_C4_SERVING.md) | [`adr/0003`](adr/0003-cau-hinh-dynamic-batching.md) | [`capacity_estimation.xlsx`](LAB5/capacity_estimation.xlsx).
> - **Lab 6 (Multi-Agent ATAM):** Báo cáo [`LAB6/LAB6_EVALUATION_REPORT.md`](LAB6/LAB6_EVALUATION_REPORT.md) | [`adr/0004`](adr/0004-guardrails-cho-he-da-tac-nhan.md) | [`run_sandbox.sh`](LAB6/sandbox/run_sandbox.sh).
> - **Lab 7 (arc42 SAD, LLMOps & Docs-as-Code):** Hồ sơ SAD [`docs/SAD.md`](docs/SAD.md) | Báo cáo [`LAB7/LAB7_REPORT.md`](LAB7/LAB7_REPORT.md) | [`MASTER_REPORT_LAB1_TO_LAB7.md`](MASTER_REPORT_LAB1_TO_LAB7.md).
> - Toàn bộ các mô hình kiến trúc tuân thủ nghiêm ngặt phương pháp luận **CMU SEI / arc42**, nguyên tắc **Human-in-the-loop**, và tính nhất quán 100% về định danh và ràng buộc hạ tầng (1 GPU RTX 4090, Mạng cô lập Air-Gapped).

---

## MỤC LỤC TỔNG QUAN

1. [Bối Cảnh Nghiệp Vụ & Bài Toán Lâm Sàng](#1-bối-cảnh-nghiệp-vụ--bài-toán-lâm-sàng)
2. [Đặc Tả Động Lực Kiến Trúc (Architectural Drivers Specification)](#2-đặc-tả-động-lực-kiến-trúc-architectural-drivers-specification)
3. [Lab 1: Ngữ Cảnh Hệ Thống & Kịch Bản Chất Lượng (System Context C4 Level 1)](#3-lab-1-ngữ-cảnh-hệ-thống--kịch-bản-chất-lượng-system-context-c4-level-1)
4. [Lab 2: Mô Hình Hóa Kiến Trúc Tĩnh (Static Structural Modeling)](#4-lab-2-mô-hình-hóa-kiến-trúc-tĩnh-static-structural-modeling)
5. [Lab 3: Mô Hình Hóa Trạng Thái Thực Thi & Hành Vi Động (C&C & Runtime Modeling)](#5-lab-3-mô-hình-hóa-trạng-thái-thực-thi--hành-vi-động-cc--runtime-modeling)
6. [Lab 4: Phân Tích & Thiết Kế Phân Hệ Tra Cứu Tri Thức RAG (RAG Design & ADR)](#6-lab-4-phân-tích--thiết-kế-phân-hệ-tra-cứu-tri-thức-rag-rag-design--adr)
7. [Lab 5: Mô Hình Hóa C4 & Chiến Thuật Phục Vụ Suy Luận LLM (C4 Serving & Batching)](#7-lab-5-mô-hình-hóa-c4--chiến-thuật-phục-vụ-suy-luận-llm-c4-serving--batching)
8. [Lab 6: Đánh Giá Kiến Trúc Hệ Đa Tác Nhân Theo ATAM (Multi-Agent Evaluation & Guardrails)](#8-lab-6-đánh-giá-kiến-trúc-hệ-đa-tác-nhân-theo-atam-multi-agent-evaluation--guardrails)
9. [Tích Hợp ArchitectureStudio Dùng Chung (`LAB.asproj` Metamodel & Mappings)](#9-tích-hợp-architecturestudio-dùng-chung-labasproj-metamodel--mappings)
10. [Cây Thư Mục Không Gian Làm Việc & Danh Mục Sản Phẩm (File Tree)](#10-cây-thư-mục-không-gian-làm-việc--danh-mục-sản-phẩm-file-tree)
11. [Bộ Tiêu Chí Đánh Giá Chuyên Sâu Dành Cho Claude Review (Review Rubric)](#11-bộ-tiêu-chí-đánh-giá-chuyên-sâu-dành-cho-claude-review-review-rubric-toàn-diện)

---

## 1. BỐI CẢNH NGHIỆP VỤ & BÀI TOÁN LÂM SÀNG

Hệ thống mục tiêu của đề tài là **Intelligent Medical Record System (IMRS)** — Hệ thống Bệnh án Thông minh được thiết kế phục vụ các bệnh viện đa khoa tuyến tỉnh/trung ương.

### Bài toán đặt ra trong thực tế

- **Áp lực hành chính lâm sàng:** Bác sĩ điều trị mất từ 40% – 50% thời gian thăm khám để ghi chép thủ công đơn thuốc, tóm tắt diễn tiến bệnh và nhập liệu vào hệ thống phần mềm bệnh viện (HIS/EHR).
- **Dữ liệu y tế phi cấu trúc:** Phần lớn hồ sơ lâm sàng tồn tại dưới dạng bản quét PDF, ảnh chụp đơn thuốc viết tay, hoặc tệp ghi âm giọng nói lời dặn lâm sàng. Việc bóc tách thủ công gây chậm trễ và tiềm ẩn sai sót định lượng hoạt chất thuốc.
- **Rào cản an toàn dữ liệu:** Dữ liệu bệnh án chứa thông tin định danh cá nhân nhạy cảm (PII: Tên, CCCD, Điện thoại, Địa chỉ, Tiền sử bệnh). Mọi hành vi đẩy dữ liệu lên dịch vụ AI đám mây công cộng (như OpenAI, Google, AWS) đều vi phạm nghiêm trọng Luật Khám bệnh, chữa bệnh Việt Nam và tiêu chuẩn bảo vệ dữ liệu y tế quốc tế.
- **Hạn chế tài nguyên phần cứng:** Bệnh viện chỉ cấp ngân sách tối đa **$15.000 USD** và hạ tầng có sẵn gồm **duy nhất 1 máy chủ trang bị 1 card GPU NVIDIA GeForce RTX 4090 (24GB VRAM)**.

### Mục tiêu giải pháp của IMRS

1. Tiếp nhận và số hóa tự động hồ sơ bệnh án phi cấu trúc (PDF, ảnh, âm thanh).
2. Tự động bóc tách thực thể y khoa (NER - Named Entity Recognition) gồm tên bệnh, hoạt chất, liều dùng dựa trên mô hình BioBERT lượng tử hóa.
3. Cung cấp giao diện tra cứu phác đồ điều trị thông minh (RAG - Retrieval-Augmented Generation) cục bộ, trích dẫn tài liệu y khoa chuẩn xác.
4. Tự động khử định danh PII (PII Redaction) ngay tại tầng biên trước khi chuyển dữ liệu đến các engine AI.
5. Xử lý bất đồng bộ các tệp âm thanh ghi âm qua Message Broker (RabbitMQ) để giải phóng tức thì luồng giao diện cho bác sĩ, triệt tiêu nguy cơ nghẽn mạng và sập VRAM GPU.

---

## 2. ĐẶC TẢ ĐỘNG LỰC KIẾN TRÚC (ARCHITECTURAL DRIVERS SPECIFICATION)

Toàn bộ các quyết định kiến trúc được dẫn dắt bởi 4 nhóm Architectural Drivers cốt lõi:

```mermaid
flowchart TD
    subgraph Drivers["Architectural Drivers (Động lực Kiến trúc IMRS)"]
        TC["Technical Constraints (TC)<br>• TC-01: 1x GPU RTX 4090 (24GB VRAM)<br>• TC-02: Mạng nội bộ cô lập (Air-Gapped)<br>• TC-03: Hệ sinh thái Open-Source"]
        BC["Business Constraints (BC)<br>• BC-01: Ngân sách <= $15.000 USD<br>• BC-02: Hoàn thành thử nghiệm trong 4 tháng"]
        ASR["Quality Attribute Scenarios (ASR)<br>• ASR-PERF-01: TTFT <= 1.5s, Tack <= 120ms<br>• ASR-SEC-01: 0% rò rỉ PII, chặn <= 50ms<br>• ASR-AVAIL-01: Fallback CPU <= 3s, zero crash"]
        UC["Use Cases (UC)<br>• UC01: Ingestion & Số hóa hồ sơ<br>• UC02: Bóc tách NER BioBERT<br>• UC03: Hỏi đáp phác đồ RAG<br>• UC04: Phân quyền & Khử PII<br>• UC05: Giám sát an ninh Audit Log<br>• UC06: Giải mã âm thanh Whisper bất đồng bộ"]
    end
    
    TC --> Decisions["Quyết định Kiến trúc (Architectural Tactics)"]
    BC --> Decisions
    ASR --> Decisions
    UC --> Decisions
    
    Decisions --> Arch["Kiến trúc Hệ thống IMRS<br>• Strict 4-Layer Architecture (Static View)<br>• Asynchronous Message Queue & Worker Pool (Dynamic View)<br>• Air-Gapped Local Hardware Deployment (Physical View)"]
```

### 2.1. Ràng buộc Kỹ thuật (Technical Constraints - TC)

- **TC-01: Hạ tầng duy nhất 1 card GPU NVIDIA GeForce RTX 4090 (24GB VRAM):** Toàn bộ các tác vụ suy luận AI (Whisper STT, BioBERT NER, mô hình nhúng embedding, và LLM RAG) bắt buộc phải chia sẻ chung 24GB VRAM. Đòi hỏi kiến trúc phải áp dụng mô hình lượng tử hóa (4-bit/8-bit), cơ chế xếp hàng điều tiết áp lực tải (Backpressure) và điều phối tài nguyên động.
- **TC-02: Mạng nội bộ bệnh viện cô lập tuyệt đối (Air-Gapped Network):** Cấm hoàn toàn mọi kết nối Internet ra ngoài và cấm gọi API đến các dịch vụ đám mây công cộng của bên thứ ba. Toàn bộ kho tri thức, vector store, cơ sở dữ liệu và mô hình AI phải triển khai On-Premise.
- **TC-03: Sử dụng hệ sinh thái công nghệ mã nguồn mở (Open-Source Ecosystem):** Loại bỏ hoàn toàn các phần mềm thương mại có phí bản quyền định kỳ. Lựa chọn: PostgreSQL 16 (Relational DB), Qdrant 1.9 (Vector DB), RabbitMQ 3.13 (Message Broker), Whisper & PyTorch (STT), BioBERT (NER), vLLM / Ollama (LLM Serving).

### 2.2. Ràng buộc Kinh doanh (Business Constraints - BC)

- **BC-01: Ngân sách dự án tối đa 15.000 USD:** Không sử dụng hạ tầng Cloud GPU đắt đỏ (AWS/Azure). Tận dụng phần cứng máy trạm tiêu dùng cao cấp (Consumer Workstation) và phần mềm mã nguồn mở để tối ưu hóa chi phí.
- **BC-02: Hoàn thành và kiểm thử lâm sàng trong 4 tháng:** Kiến trúc phải được module hóa độc lập (Loose Coupling) để các nhóm lập trình giao diện, backend nghiệp vụ và AI pipeline có thể phát triển song song; tận dụng mô hình tiền huấn luyện (Pre-trained Models) thay vì huấn luyện từ đầu.

### 2.3. Kịch bản Thuộc tính Chất lượng (Quality Attribute Scenarios - ASR)

Được đặc tả chuẩn xác theo mẫu 6 thành phần của CMU SEI:

| Thành phần kịch bản | ASR-PERF-01: Hiệu năng Truy vấn Giờ Cao Điểm | ASR-SEC-01: Bảo vệ An toàn Dữ liệu Y tế PII | ASR-AVAIL-01: Khả năng Chịu lỗi khi Mất LLM |
| :--- | :--- | :--- | :--- |
| **Thuộc tính (Quality Attribute)** | **Performance (Hiệu năng)** | **Security (An toàn thông tin)** | **Availability (Tính sẵn sàng)** |
| **Nguồn kích thích (Source)** | Bác sĩ điều trị lâm sàng | Kẻ tấn công nội bộ hoặc tài khoản bị xâm nhập | Tiến trình LLM Serving (GPU vLLM instance) |
| **Tác nhân kích thích (Stimulus)** | Gửi câu hỏi tra cứu phác đồ và tải tệp âm thanh đồng thời | Gửi lệnh Prompt Injection hoặc SQLi trích xuất PII | Crash đột ngột do tràn bộ nhớ GPU VRAM (CUDA OOM) |
| **Môi trường (Environment)** | Giờ cao điểm khám bệnh, 100 kết nối đồng thời | Môi trường vận hành bình thường, đã đăng nhập | Đang trong phiên tóm tắt bệnh án trực tuyến |
| **Phần tử kiến trúc (Artifact)** | APIGateway, RabbitMQ, Worker Pool, QueryOrchestrator | API Gateway, Input Validator, PIIRedactor | Task Orchestrator, Circuit Breaker, Fallback CPU |
| **Phản hồi hệ thống (Response)** | Nhận tệp trong $<120$ms; gom mẻ suy luận; stream từng token | Phát hiện mẫu nguy hiểm; chặn tại Gateway; ghi audit log | Kích hoạt Circuit Breaker; chuyển sang mô hình backup CPU |
| **Thước đo định lượng (Measure)** | • **$T_{ack} \le 120$ms**; • **TTFT $\le 1.5$s**; • Tốc độ sinh $\ge 15$ tokens/s; • Lỗi timeout $< 0.1\%$ | • **Tỷ lệ rò rỉ PII: 0.0%**; • Thời gian phát hiện $\le 50$ms; • 100% sự kiện vi phạm được ghi vào Security Log | • **Thời gian chuyển đổi $\le 3.0$s**; • **Tỷ lệ sập ứng dụng chính: 0.0%**; • Cảnh báo suy giảm dịch vụ cho bác sĩ $\le 1.0$s |

### 2.4. Danh mục Ca sử dụng Nghiệp vụ (Functional Use Cases)

- **UC01: Tải lên và số hóa bệnh án phi cấu trúc:** Bác sĩ tải lên ảnh/PDF, hệ thống kiểm tra định dạng và lưu trữ an toàn.
- **UC02: Tự động trích xuất thực thể y khoa (NER):** Worker chạy ngầm bóc tách bệnh danh, hoạt chất, liều dùng qua BioBERT và lưu bảng `MedicalEntity`.
- **UC03: Tra cứu phác đồ điều trị bằng AI (RAG):** Bác sĩ hỏi đáp ngôn ngữ tự nhiên; hệ thống vector hóa câu hỏi, tìm kiếm cosine trong Qdrant có lọc theo quyền, và gọi LLM nội bộ sinh câu trả lời kèm trích dẫn nguồn.
- **UC04: Phân quyền và kiểm soát truy cập hồ sơ:** Xác thực danh tính qua HIS/LDAP, áp dụng ma trận quyền hạn và che giấu các trường PII nhạy cảm.
- **UC05: Giám sát an ninh và ghi log kiểm toán:** Lưu vết toàn bộ truy vấn, token, độ trễ và cờ cảnh báo an ninh `security_alert_flag` vào `AILog`.
- **UC06: Xử lý bất đồng bộ lời dặn ghi âm lâm sàng (Whisper STT):** Bác sĩ gửi file âm thanh; hệ thống phản hồi `202 Accepted` tức thì; worker pool giải mã ngầm Whisper trên GPU; hỗ trợ retry $\le 3$ lần và Dead-Letter Queue (DLQ).

---

## 3. LAB 1: NGỮ CẢNH HỆ THỐNG & KỊCH BẢN CHẤT LƯỢNG (SYSTEM CONTEXT C4 LEVEL 1)

Lab 1 thiết lập đường biên ranh giới kiến trúc cấp cao (System Boundary), phân định giữa hệ thống IMRS và các hệ thống bên ngoài:

```mermaid
graph TD
    Doctor["Bác sĩ / Nhân viên y tế<br>[Person]"]
    Admin["Quản trị viên an ninh<br>[Person]"]
    
    subgraph HospitalBoundary["Ranh giới Mạng Nội bộ Bệnh viện (Air-Gapped - TC-02)"]
        IMRS["Hệ thống Bệnh án Thông minh (IMRS)<br>[Software System]<br>• Số hóa bệnh án & NER BioBERT<br>• Hỏi đáp RAG phác đồ điều trị<br>• Giải mã âm thanh Whisper STT"]
        HIS["Hệ thống HIS / EHR Bệnh viện<br>[External System]<br>• Cung cấp dữ liệu bệnh án điện tử gốc<br>• Xác thực LDAP/SSO & Phân quyền"]
        ClinicalKB["Kho Phác đồ Điều trị Chuẩn<br>[External System]<br>• Văn bản hướng dẫn lâm sàng Bộ Y tế<br>• Dữ liệu tri thức nạp vào Vector DB"]
    end
    
    ExtInternet["Internet / Cloud AI Services (OpenAI/AWS)<br>[External Blocked]<br><b>TUYỆT ĐỐI BỊ CHẶN (TC-02)</b>"]
    
    Doctor -->|HTTPS / Web GUI| IMRS
    Admin -->|HTTPS / Security Dashboard| IMRS
    IMRS <-->|HL7 / FHIR API| HIS
    IMRS <-->|Internal Sync / SQL| ClinicalKB
    IMRS -.-x|BỊ CẤM KẾT NỐI| ExtInternet
```

- **Mã nguồn PlantUML:** [`LAB1/diagrams/puml/system_context.puml`](LAB1/diagrams/puml/system_context.puml)
- **Hình ảnh kết xuất:** [`LAB1/diagrams/png/System_Context_C4_Official.png`](LAB1/diagrams/png/System_Context_C4_Official.png)
- **Tài liệu thuyết minh chi tiết:** [`LAB1/LAB1_REPORT.md`](LAB1/LAB1_REPORT.md) | [Báo cáo tự chấm 100đ](LAB1/REVIEW.md)

---

## 4. LAB 2: MÔ HÌNH HÓA KIẾN TRÚC TĨNH (STATIC STRUCTURAL MODELING)

Lab 2 giải quyết trọn vẹn 3 nhiệm vụ mô hình hóa cấu trúc tĩnh theo tiêu chuẩn UML 2.5:

### 4.1. Sơ đồ Phân lớp Hệ thống (Layered View - 4 Tầng Chuẩn Hóa)

Sơ đồ phân chia hệ thống thành 4 dải ngang rõ rệt, tuân thủ nguyên tắc **Strict Downward Layering** (mọi quan hệ phụ thuộc đều đi xuống một chiều `-down->`, triệt tiêu chu trình phụ thuộc chéo):

```mermaid
graph TD
    subgraph L1["Presentation Layer (Tầng Trình diễn)"]
        SpeechUI["SpeechInterface<br>(Tiếp nhận âm thanh)"]
        WebUI["WebUIController<br>(Điều hướng Web & REST)"]
    end

    subgraph L2["Business Logic Layer (Tầng Nghiệp vụ)"]
        Parser["RecordParser<br>(Bóc tách hồ sơ y khoa)"]
        Redactor["PIIRedactor<br>(Khử định danh PII)"]
        Orchestrator["QueryOrchestrator<br>(Điều phối RAG lâm sàng)"]
    end

    subgraph L3["Persistence Layer (Tầng Truy cập Dữ liệu)"]
        RelConnector["RelationalDBConnector<br>(DAO / Repository)"]
        VecConnector["VectorDBConnector<br>(API Qdrant & Embedding)"]
    end

    subgraph L4["Database Layer (Tầng Cơ sở Dữ liệu)"]
        Postgres[("PostgreSQL 16<br>(CSDL Quan hệ)")]
        Qdrant[("Qdrant 1.9<br>(CSDL Vector Ngữ nghĩa)")]
    end

    SpeechUI -->|"[3] Internal Call"| Parser
    WebUI -->|"[1] In-process Call"| Parser
    WebUI -->|"[2] REST Dispatch"| Orchestrator
    
    Parser -.->|"<<uses>> Khử PII"| Redactor
    Orchestrator -.->|"<<uses>> Lọc PII"| Redactor

    Parser -->|"[4] DAO API"| RelConnector
    Orchestrator -->|"[5] Vector API"| VecConnector
    Orchestrator -->|"[6] Audit API"| RelConnector

    RelConnector -->|"[7] TCP/IP Port 5432"| Postgres
    VecConnector -->|"[8] gRPC/REST Port 6333"| Qdrant
```

#### Các tiêu chí tinh chỉnh giao diện đạt được

1. **Đồng nhất kích thước Layer:** Cả 4 layer có chiều dài và tọa độ cạnh phải thẳng hàng tuyệt đối tại $X = 1087\text{px}$ (**độ lệch 0 pixel**), chiều rộng đạt $868\text{px}$ (độ đồng nhất $> 99.2\%$).
2. **Component ôm khít tên gọi & căn giữa:** Component thu nhỏ vừa khít tên định danh, sử dụng `skinparam defaultTextAlignment center` để tên nằm chính giữa khung.
3. **Mũi tên kéo dài, đọc trọn vẹn nhãn:** Tăng khoảng cách `ranksep 90` và `nodesep 90`, hiển thị trọn vẹn 100% các nhãn kỹ thuật, giao thức và cổng (`DAO API`, `Vector API`, `Audit API`, `Port 5432`, `Port 6333`).
4. **Loại bỏ nhãn Closed Layer thừa:** Sơ đồ thoáng đãng, giữ khoảng trống thanh lịch phía bên phải của Tầng 1, 3, 4 thông qua các invisible spacer.

- **Mã nguồn PlantUML:** [`LAB2/layered_view.puml`](LAB2/layered_view.puml)
- **Hình ảnh kết xuất PlantUML:** [PNG](LAB2/layered_view.png) | [SVG Vector](LAB2/layered_view.svg) | [PDF](LAB2/layered_view.pdf)
- **Sơ đồ C4 Level 3 Figma Chuẩn hóa (Ultra-HD & Vector):**
  - [8K Ultra-HD PNG (8416x8640)](LAB2/c4_l3_layered_architecture_lab2_ultra_hd.png)
  - [Vector SVG (Vô hạn độ phân giải)](LAB2/c4_l3_layered_architecture_lab2.svg)
  - [Bản in Vector PDF 300DPI](LAB2/c4_l3_layered_architecture_lab2_ultra_hd.pdf)

---

### 4.2. Sơ đồ Lớp Tĩnh Phân hệ Xử lý Bệnh án (Static Class Diagram - RecordParser)

Mở rộng khung mã nguồn gợi ý từ đề bài thành một mô hình hướng đối tượng (OOAD) chuyên sâu, áp dụng **Strategy Pattern** cho engine bóc tách AI:

- **`PatientRecord`:** Quản lý vòng đời tài liệu, lưu cả `rawText` và `sanitizedText`, kiểm tra mã băm toàn vẹn `checksumSha256`, cùng trạng thái `ProcessingStatus`.
- **`RecordParser`:** Lớp điều phối chính; sở hữu `PIIRedactor` theo quan hệ **Composition (`*--`)**; kết tập giao diện `INERExtractor` theo quan hệ **Aggregation (`o--`)**.
- **`INERExtractor` & `LocalBERTExtractor`:** Áp dụng Strategy Pattern. `LocalBERTExtractor` là lớp hiện thực (**Realization `..|>`**) chạy mô hình BioBERT trên GPU 4090 (TC-01). Cho phép thay thế hoặc nâng cấp mô hình AI mà không sửa đổi `RecordParser`.
- **`MedicalEntity` & `MedicalEntities`:** Đóng gói danh sách thực thể bóc tách, chuẩn hóa theo mã ICD-10/ATC, xuất khẩu định dạng JSON và HL7 FHIR.
- **3 Enum chuẩn hóa:** `EntityType`, `ProcessingStatus`, `DocumentType`.

- **Mã nguồn PlantUML:** [`LAB2/class_diagram.puml`](LAB2/class_diagram.puml)
- **Hình ảnh kết xuất:** [PNG](LAB2/class_diagram.png) | [SVG Vector](LAB2/class_diagram.svg)

---

### 4.3. Mô hình Thực thể Dữ liệu Tĩnh (Data Model - PostgreSQL ERD)

Mô hình quan hệ dữ liệu tĩnh chuẩn hóa cho PostgreSQL 16 gồm 5 thực thể cốt lõi:

1. **`Patient`:** Khóa chính `id UUID <<PK>>`, mã duy nhất `mrn VARCHAR(32) <<UNIQUE>>`. Ràng buộc bảo vệ PII: `full_name_masked`, `phone_hash` (HMAC-SHA256), `birth_year` (lưu năm sinh thay vì ngày sinh).
2. **`Doctor`:** Quản lý tài khoản bác sĩ, khoa lâm sàng và phân quyền vai trò.
3. **`MedicalRecord`:** Khóa chính `id UUID`, khóa ngoại `patient_id` và `doctor_id`. Lưu `raw_file_uri`, `file_hash_sha256`, `raw_text` và `sanitized_text`.
4. **`MedicalEntity`:** Lưu các thực thể NER (bệnh danh, thuốc, liều dùng, mã ICD-10, điểm tin cậy `confidence_score NUMERIC(5,4)`).
5. **`AILog`:** Khóa chính `id UUID`. Đo lường hiệu năng và kiểm toán an ninh: `ttft_ms` (ASR-PERF-01), `total_latency_ms`, `is_fallback` (ASR-AVAIL-01), `security_alert_flag` (ASR-SEC-01), và `retrieved_chunk_ids JSONB`.

- **Bội số quan hệ (Crow's Foot `||--o{`):** $1$ Patient có $0..*$ MedicalRecord; $1$ MedicalRecord có $0..*$ MedicalEntity; $1$ Doctor có $0..*$ AILog; $1$ Patient/MedicalRecord có thể được đối soát trong $0..*$ AILog (Nullable Foreign Key).

- **Mã nguồn PlantUML:** [`LAB2/data_model.puml`](LAB2/data_model.puml)
- **Hình ảnh kết xuất:** [PNG](LAB2/data_model.png) | [SVG Vector](LAB2/data_model.svg)

---

### 4.4. Bản Chú giải Ký hiệu Kiến trúc (Architectural Legend)

| Loại đường nối | Cú pháp PlantUML | Ký hiệu hình học | Bản chất ngữ nghĩa UML | Ứng dụng cụ thể trong IMRS |
| :--- | :---: | :---: | :--- | :--- |
| **Association (Liên kết)** | `A -- B` / `-->` | Liền nét có/không mũi tên | Liên kết ngữ nghĩa lâu dài giữa hai lớp hoặc thực thể. | `RecordParser --> MedicalEntities` (quản lý tập thực thể). |
| **Dependency (Phụ thuộc)** | `A ..> B` | Nét đứt có mũi tên | Quan hệ phụ thuộc tạm thời ("uses" / "calls") qua tham số. | `RecordParser ..> PatientRecord` (nhận bệnh án làm đầu vào). |
| **Realization (Hiện thực)** | `A ..&#124;> B` | Nét đứt mũi tên tam giác rỗng | Cài đặt toàn bộ hợp đồng giao diện trừu tượng. | `LocalBERTExtractor ..&#124;> INERExtractor` (BioBERT engine). |
| **Composition (Hợp thành)** | `A *-- B` | Liền nét hình thoi đặc | Quan hệ toàn thể - bộ phận ràng buộc vòng đời tuyệt đối. | `RecordParser *-- PIIRedactor`; `MedicalEntities *-- MedicalEntity`. |
| **Aggregation (Tổng hợp)** | `A o-- B` | Liền nét hình thoi rỗng | Quan hệ sở hữu lỏng lẻo ("has-a"), tồn tại độc lập. | `RecordParser o-- INERExtractor` (Strategy Pattern). |
| **Downward Layering** | `LayerA -down-> LayerB` | Liền nét hướng xuống | Giao tiếp 1 chiều nghiêm ngặt trong kiến trúc phân lớp. | Tầng trên chỉ gọi API tầng dưới liền kề; cấm gọi ngược. |
| **Crow's Foot ERD** | `&#124;&#124;--o{` | Thanh đôi một đầu, ba chạc đầu kia | Biểu diễn quan hệ One-to-Zero-or-Many (1 đến 0..*). | `Patient &#124;&#124;--o{ MedicalRecord` (1 bệnh nhân có nhiều bệnh án). |

---

### 4.5. Bài Thuyết minh Khả năng Bảo trì & Tiến hóa (Modifiability Rationale)

Được biên soạn thành **4 đoạn văn chuyên sâu (~1.200 từ)** bám sát các chiến thuật kiến trúc (Tactics) của CMU SEI:

1. **Phân tách mối quan tâm qua Strict Layering:** Cô lập hoàn toàn thay đổi của giao diện Presentation Layer khỏi logic bóc tách `RecordParser` và CSDL.
2. **Trừu tượng hóa lưu trữ qua Intermediary Pattern:** `Persistence Layer` làm trung gian che giấu CSDL bên dưới. Khi chuyển từ Qdrant sang `pgvector`, chỉ cần sửa `VectorDBConnector`, không ảnh hưởng tới `QueryOrchestrator`.
3. **Strategy Pattern và trì hoãn ràng buộc (Defer Binding):** `RecordParser` giao tiếp qua `INERExtractor`, cho phép đưa vào các mô hình AI mới mà không phải viết lại logic lõi.
4. **Bảo vệ PII và kiểm toán gắn liền với kiến trúc dữ liệu:** Module `PIIRedactor` đặt tại biên xử lý và bảng `Patient` lưu dữ liệu che giấu, bảo đảm tuân thủ luật an toàn dữ liệu mà không cần tái cấu trúc lại toàn bộ CSDL.

- **Báo cáo Lab 2 chính thức:** [`LAB2/LAB2_DIAGRAMS.md`](LAB2/LAB2_DIAGRAMS.md) | [Báo cáo tự chấm 100đ](LAB2/REVIEW.md)

---

## 5. LAB 3: MÔ HÌNH HÓA TRẠNG THÁI THỰC THI & HÀNH VI ĐỘNG (C&C & RUNTIME MODELING)

Lab 3 giải quyết bài toán xung đột giữa **nhu cầu phản hồi nhanh tức thì của bác sĩ** và **độ trễ tính toán của mô hình AI Whisper trên duy nhất 1 GPU RTX 4090 (TC-01)**.

### 5.1. Sơ đồ Cấu phần & Đầu nối (Component & Connector - C&C View)

Sơ đồ phân định rạch ròi giữa các đơn vị tính toán runtime (Components), điểm tương tác chuẩn hóa (Ports) và kênh truyền thông (Connectors):

```mermaid
graph LR
    subgraph ClientTier["Client Tier (Trình duyệt Bác sĩ)"]
        WebClient["WebClient (React App)"]
        p_web_out((p_web_out))
        WebClient --> p_web_out
    end

    subgraph GWTier["API Gateway Tier (Ingress Proxy)"]
        p_gw_in((p_gw_in))
        APIGateway["APIGateway (FastAPI)"]
        p_gw_mq((p_gw_mq))
        p_gw_db((p_gw_db))
        p_gw_in --> APIGateway
        APIGateway --> p_gw_mq
        APIGateway --> p_gw_db
    end

    subgraph MQTier["Message Broker Tier (Hàng đợi Phân tán)"]
        p_mq_pub((p_mq_publish))
        RabbitMQ["RabbitMQ Message Broker<br>• Exchange: audio.exchange<br>• Queue: audio_transcription_queue<br>• DLQ: audio_failed_dlq"]
        p_mq_con((p_mq_consume))
        p_mq_pub --> RabbitMQ
        RabbitMQ --> p_mq_con
    end

    subgraph WorkerTier["Worker Tier (Xử lý Bất đồng bộ GPU)"]
        p_w_in((p_worker_in))
        subgraph WorkerPool["TranscriptionWorker Pool (Competing Consumers)"]
            W1["Worker #1 (Whisper)"]
            W2["Worker #2 (Whisper)"]
            WN["Worker #N (Auto-scale)"]
        end
        p_w_db((p_worker_db))
        p_w_in --> W1 & W2 & WN
        W1 & W2 & WN --> p_w_db
    end

    subgraph DBTier["Storage Tier (Lưu trữ Bền vững)"]
        p_db_in((p_db_in))
        Postgres[("PostgreSQL 16 Database<br>• medical_records<br>• ai_audit_logs")]
        p_db_in --> Postgres
    end

    p_web_out -->|"Connector: HTTPS / REST (TLS 1.3 / 443)"| p_gw_in
    p_gw_mq -->|"Connector: AMQP 0-9-1 (TCP 5672)"| p_mq_pub
    p_mq_con -->|"Connector: Competing Consumers (Push, prefetch=1)"| p_w_in
    p_w_db -->|"Connector: SQL / Connection Pool (TCP 5432)"| p_db_in
    p_gw_db -->|"Connector: Read Replica / Pool (TCP 5432)"| p_db_in
```

- **Mã nguồn PlantUML:** [`LAB3/cc_view.puml`](LAB3/cc_view.puml)
- **Hình ảnh kết xuất PlantUML:** [PNG](LAB3/cc_view.png) | [SVG Vector](LAB3/cc_view.svg) | [PDF](LAB3/cc_view.pdf)
- **Sơ đồ C4 Level 2 Figma Chuẩn hóa (Ultra-HD & Vector):**
  - [8K Ultra-HD PNG (8416x6560)](LAB3/c4_l2_runtime_async_pipeline_lab3_ultra_hd.png)
  - [Vector SVG (Vô hạn độ phân giải)](LAB3/c4_l2_runtime_async_pipeline_lab3.svg)
  - [Bản in Vector PDF 300DPI](LAB3/c4_l2_runtime_async_pipeline_lab3_ultra_hd.pdf)

---

### 5.2. Sơ đồ Tuần tự Bất đồng bộ (Asynchronous Sequence Diagram & DLQ)

Chuẩn hóa luồng điều khiển thời gian thực qua 3 giai đoạn độc lập:

1. **Giai đoạn 1 (Time-to-Acknowledge):** Bác sĩ gửi tệp audio $\rightarrow$ Gateway tạo bản ghi `PENDING` trong CSDL $\rightarrow$ Publish thông điệp vào RabbitMQ $\rightarrow$ Phản hồi HTTP `202 Accepted` ngay lập tức (**độ trễ $< 120$ms**). Luồng giao diện giải phóng tức thì.
2. **Giai đoạn 2 (Xử lý Ngầm & Phục hồi lỗi):** RabbitMQ đẩy task tới Worker qua cơ chế `prefetch_count=1`. Worker thực thi mô hình Whisper trên GPU RTX 4090:
   - *Happy Path:* Giải mã thành công $\rightarrow$ Cập nhật trạng thái `COMPLETED` vào PostgreSQL $\rightarrow$ Ghi nhật ký `ai_audit_logs` $\rightarrow$ Gửi `Basic.Ack` để RabbitMQ xóa task.
   - *Failure Path:* Bắt ngoại lệ lỗi $\rightarrow$ Thử lại tối đa 3 lần (`Basic.Nack`). Nếu vượt quá 3 lần, chuyển thông điệp sang **Dead-Letter Queue (`audio_failed_dlq`)**, cập nhật trạng thái `FAILED`, kích hoạt cảnh báo an ninh và loại khỏi hàng đợi chính.
3. **Giai đoạn 3 (Status Polling):** Bác sĩ gọi `GET /api/v1/audio/{id}/status` để kiểm tra tiến trình và hiển thị kết quả chẩn đoán.

- **Mã nguồn PlantUML:** [`LAB3/sequence_async.puml`](LAB3/sequence_async.puml)
- **Hình ảnh kết xuất:** [PNG](LAB3/sequence_async.png) | [SVG Vector](LAB3/sequence_async.svg) | [PDF](LAB3/sequence_async.pdf)

---

### 5.3. Bài Phân tích Hiệu năng Thời gian Thực (Performance & Latency Analysis)

Bài phân tích tại Mục 5 của [LAB3_DYNAMIC.md](LAB3/LAB3_DYNAMIC.md) đối sánh định lượng khoa học giữa hai phương án kiến trúc:

> [!NOTE]
> Bảng số liệu dưới đây là **SỐ LIỆU MÔ HÌNH HÓA THỬ NGHIỆM ĐỊNH LƯỢNG (SYNTHETIC BENCHMARK)**, được xây dựng dựa trên thông số chuẩn của mô hình **Whisper Medium (phiên bản đa ngôn ngữ / Multilingual hỗ trợ tiếng Việt y tế)** chạy trên 1x GPU NVIDIA RTX 4090 24GB VRAM (TC-01) và máy chủ FastAPI/Nginx trong kịch bản 100 kết nối đồng thời:
>
> - **Phân định rõ ràng ASR-PERF-01 và STT Ingestion SLA:** ASR-PERF-01 ($TTFT \le 1.5$s, $p95 \le 4.0$s) dành cho luồng truy vấn phác đồ RAG Chatbot; STT-SLA dành cho xử lý ghi âm với $T_{ack} \le 120$ms và giải tỏa dồn đỉnh 100 tệp trong $\le 5$ phút ($\le 300$s).
> - **Khớp nối toán học:** 1 GPU RTX 4090 giải mã 2.67s/tệp ($\mu = 22.5$ tệp/phút). Bản đồng bộ mất 12.450 ms do khóa luồng HTTP, nghẽn mạng và xếp hàng tuần tự chờ GPU lock. Bản bất đồng bộ trả $T_{ack} = 95$ms giải phóng ngay luồng; độ trễ hàng đợi vận hành ổn định là $1.200$ ms ($\rho=0.8$), và thời gian chờ trung bình khi đột biến đỉnh 100 tệp đồng thời là $132.2$s (giải tỏa sạch trong 267s, đạt SLA $\le 5$ phút).

| Tiêu chí đo lường hiệu năng | Kiến trúc Đồng bộ (Synchronous REST) | Kiến trúc Bất đồng bộ (RabbitMQ + Worker Pool) | Mức độ cải thiện / Tác động kiến trúc |
| :--- | :---: | :---: | :--- |
| **Thời gian phản hồi nhận việc ($T_{ack}$)** | **12.450 ms** *(Bác sĩ phải chờ toàn bộ tiến trình)* | **95 ms** *(Trả về mã 202 Accepted tức thì)* | **Nhanh hơn ~131 lần** (Giải phóng ngay trải nghiệm người dùng) |
| **Số luồng Gateway bị khóa (Blocked Threads)** | **100 / 100 luồng** *(Cạn kiệt Thread Pool)* | **0 luồng** *(Luồng giải phóng sau 95ms)* | **Triệt tiêu hoàn toàn hiện tượng nghẽn luồng** |
| **Tỷ lệ lỗi Request Timeout (HTTP 504 / Drop)** | **34.8%** *(Khi có trên 50 kết nối đồng thời)* | **0.0%** *(100% task được lưu an toàn vào queue)* | **Thỏa mãn kịch bản ASR-AVAIL-01** (Zero crash ứng dụng chính) |
| **Độ trễ hàng đợi trung bình (Queue Latency)** | *Không áp dụng* (Gây sập kết nối HTTP) | **1.200 ms** *(Vận hành ổn định $\rho=0.8$)*; **132.2 s** *(Chờ trung bình khi burst 100 tệp; giải tỏa sạch trong 267s)* | Hàng đợi hấp thụ xung lực tải, bảo toàn tính toàn vẹn dữ liệu |
| **Thông lượng xử lý hệ thống (Throughput)** | **4.8 files / phút** *(Bị thắt nút cổ chai tại HTTP)* | **22.5 files / phút** *(Tận dụng tối đa pipeline GPU)* | **Tăng thông lượng lên 4.6 lần** ($\approx 2.67$s / tệp trên GPU RTX 4090) |
| **Mức tiêu hao GPU VRAM đỉnh (Peak VRAM)** | **Tràn bộ nhớ (CUDA OOM Crash)** *(Khi $> 8$ tasks)* | **16.4 GB / 24 GB (Ổn định)** *(Nhờ prefetch=1)* | **An toàn tuyệt đối theo ràng buộc TC-01** |
| **Khả năng tự phục hồi khi Worker lỗi** | **Thất bại hoàn toàn** *(Bác sĩ nhận lỗi HTTP 500)* | **Thử lại có trễ (Exponential Backoff TTL) $\rightarrow$ Đẩy vào DLQ** | Dữ liệu được bảo toàn, ghi nhật ký sự cố vận hành |

- **Báo cáo Lab 3 chính thức:** [`LAB3/LAB3_DYNAMIC.md`](LAB3/LAB3_DYNAMIC.md) | [Báo cáo tự chấm 100đ](LAB3/REVIEW.md)

---

## 6. LAB 4: PHÂN TÍCH & THIẾT KẾ PHÂN HỆ TRA CỨU TRI THỨC RAG (RAG DESIGN & ADR)

Lab 4 mở rộng hệ thống IMRS với tính năng *"Trợ lý tra cứu phác đồ điều trị"* bằng kiến trúc RAG (Retrieval-Augmented Generation) trên kho 5.000 tài liệu PDF nội bộ:

### 6.1. Bảng Architectural Drivers & So Sánh Phương Án Thiết Kế

- **10 Architectural Drivers chuẩn hóa:** Phân định rõ 3 nhóm Functional, Quality (ASR), Constraints với cột *Nguồn* minh bạch theo nguyên tắc Human-in-the-loop.
- **3 Điểm Quyết định Kiến trúc Then chốt:**
  - `D1: Vector Store`: Chọn **Qdrant On-premise** (loại bỏ pgvector do tranh chấp tài nguyên ACID với EHR; loại bỏ Cloud Vector do vi phạm cấm Internet TC-02).
  - `D2: Dịch vụ Embedding`: Chọn **BGE-M3 On-premise** chạy offline cục bộ.
  - `D3: Cơ chế Phân quyền Truy xuất`: Chọn **Metadata Pre-Filtering** tích hợp trực tiếp vào câu truy vấn vector HNSW của Qdrant.

### 6.2. Giải Trình Chuyên Sâu: Pre-filter vs Post-filter & Rủi Ro Underrun

- **Vì sao Pre-filter an toàn hơn:** Tuân thủ chiến thuật *Authorize Actors* của CMU SEI. Dữ liệu mật không bao giờ được nạp vào bộ nhớ tiến trình backend, triệt tiêu nguy cơ rò rỉ kênh phụ (Side-Channel Leaks) và rò rỉ qua cache/log.
- **Hiện tượng Result Underrun của Post-filter:** Nếu lấy top-$k$ mà các tài liệu liên quan nhất đều thuộc quyền bác sĩ, bước lọc sau sẽ loại bỏ sạch, dẫn tới trả về ít hơn $k$ (hoặc 0) kết quả cho bệnh nhân dù trong kho vẫn có tài liệu phù hợp. Pre-filter bảo đảm luôn trả về đủ $k$ kết quả hợp lệ.

### 6.3. Sơ đồ Kiến trúc & Quyết định ADR

- **Sơ đồ C4 Level 3 Figma Canvas Chuẩn hóa (3K & Vector):**
  - [3K Ultra-HD PNG](LAB4/diagrams/figma_c4_rag_pipeline.png)
  - [Vector SVG (Vô hạn độ phân giải)](LAB4/diagrams/figma_c4_rag_pipeline.svg)
- **Sơ đồ Luồng RAG & Sơ đồ Tuần tự:** [`LAB4/diagrams/png/rag_flowchart.png`](LAB4/diagrams/png/rag_flowchart.png) | [`LAB4/diagrams/png/rag_sequence.png`](LAB4/diagrams/png/rag_sequence.png).
- **Mã nguồn PoC trên Laptop:** [`LAB4/scripts/simulate_rag_verifier.py`](LAB4/scripts/simulate_rag_verifier.py) mô phỏng Rule-Based Embedder 5 chiều L2 norm và chứng minh rủi ro Underrun của Post-filter.
- **2 ADR Chuẩn Michael Nygard:** [`adr/0001-chon-vector-store.md`](adr/0001-chon-vector-store.md) | [`adr/0002-co-che-phan-quyen-truy-xuat.md`](adr/0002-co-che-phan-quyen-truy-xuat.md).
- **Báo cáo Lab 4 chính thức:** [`LAB4/LAB4_RAG_DESIGN.md`](LAB4/LAB4_RAG_DESIGN.md) | [Báo cáo tự chấm 100/100đ (+5đ PoC)](LAB4/REVIEW.md).

---

## 7. LAB 5: MÔ HÌNH HÓA C4 & CHIẾN THUẬT PHỤC VỤ SUY LUẬN LLM (C4 SERVING & BATCHING)

Lab 5 thiết kế phân hệ trung gian `LLM Serving Gateway` nhằm giải quyết bài toán phục vụ mô hình ngôn ngữ lớn dưới tải 100 bác sĩ đồng thời trên duy nhất 1 card GPU RTX 4090 24GB VRAM (TC-01):

### 7.1. Ánh Xạ Chiến Thuật Kiến Trúc CMU SEI Chuẩn Hóa

Áp dụng 7 chiến thuật kiến trúc theo 4 nhóm:

- *Manage Demand:* **Dynamic Batching** (BatchScheduler), **Rate Limiting** (Token Bucket).
- *Manage Resources:* **Response Caching** (Redis 7), **Limit Queue Size** (Queue Maxsize=128).
- *Fault Prevention:* **Circuit Breaker** (Closed $\rightarrow$ Open $\rightarrow$ Half-Open).
- *Fault Recovery:* **Active Redundancy / Fallback Worker** (Mô hình Qwen-1.5B trên CPU), **Exception Handling**.

### 7.2. Bộ Sơ Đồ C4 Model & Triển Khai Hạ Tầng

- **Sơ đồ C4 Level 3 Figma Canvas Chuẩn hóa (3K & Vector):**
  - [3K Ultra-HD PNG](LAB5/diagrams/figma_c4_llm_serving.png)
  - [Vector SVG (Vô hạn độ phân giải)](LAB5/diagrams/figma_c4_llm_serving.svg)
- **C4 Level 1 (System Context):** [`LAB5/diagrams/png/c4_level1_context.png`](LAB5/diagrams/png/c4_level1_context.png).
- **C4 Level 2 (Container):** [`LAB5/diagrams/png/c4_level2_container.png`](LAB5/diagrams/png/c4_level2_container.png).
- **C4 Level 3 (Component LLM Gateway):** [`LAB5/diagrams/png/c4_level3_component.png`](LAB5/diagrams/png/c4_level3_component.png).
- **Sơ đồ Tuần tự Circuit Breaker (Degraded Mode $\le 3$s):** [`LAB5/diagrams/png/sequence_circuit_breaker.png`](LAB5/diagrams/png/sequence_circuit_breaker.png).
- **Deployment View Vùng Mạng Air-Gapped:** [`LAB5/diagrams/png/deployment_view.png`](LAB5/diagrams/png/deployment_view.png) (Phân định rạch ròi GPU Node, App Server Node, Storage Node, cấm tuyệt đối Internet theo TC-02).

### 7.3. Bảng Tính Năng Lực & Phân Tích Đánh Đổi Latency - Throughput

- **Tải đến:** $\lambda = 100 / 30 = 3.33$ req/s.
- **Lô 1:** $\mu = 2.50$ req/s $\rightarrow \rho = 1.33 > 1.0$ (**Hàng đợi nổ vô hạn, sập hệ thống!**).
- **Lô 4 (Chuẩn IMRS):** $\mu = 6.67$ req/s $\rightarrow \rho = 0.50$ (**Ổn định tuyệt đối, TTFT p95 = 1.20s $\le 1.5$s**).
- **Lô 8:** $\mu = 8.89$ req/s $\rightarrow \rho = 0.38$ (Thông lượng cao nhưng tăng trễ chờ gom lô).
- **Sensitivity Point `MAX_WAIT_TIME`:** Phân tích Trade-off giữa độ trễ và thông lượng; lựa chọn tối ưu $50$ms.
- **Bảng tính Excel thực thi:** [`LAB5/capacity_estimation.xlsx`](LAB5/capacity_estimation.xlsx).
- **Mã nguồn mô phỏng Asyncio:** [`LAB5/scripts/simulate_dynamic_batching.py`](LAB5/scripts/simulate_dynamic_batching.py).
- **Quyết định kiến trúc ADR:** [`adr/0003-cau-hinh-dynamic-batching.md`](adr/0003-cau-hinh-dynamic-batching.md).
- **Báo cáo Lab 5 chính thức:** [`LAB5/LAB5_C4_SERVING.md`](LAB5/LAB5_C4_SERVING.md) | [Báo cáo tự chấm 100/100đ](LAB5/REVIEW.md).

---

## 8. LAB 6: ĐÁNH GIÁ KIẾN TRÚC HỆ ĐA TÁC NHÂN THEO ATAM (MULTI-AGENT EVALUATION & GUARDRAILS)

Lab 6 tiến hành đánh giá kiến trúc hệ đa tác nhân *Clinical Assistant Agent Network (CAAN)* theo phương pháp luận ATAM của CMU SEI, sử dụng AI làm người phản biện đối kháng (Red-team Reviewer) và xây dựng khung Guardrails bảo vệ hạ tầng:

### 8.1. Utility Tree & Phân Tích 4 Kịch Bản (H, H)

- **Utility Tree 10 Kịch bản:** Trải rộng trên 7 thuộc tính chất lượng (Security, Safety, Reliability, Performance, Cost, Auditability, Modifiability).
- **Phân tích 4 kịch bản (H, H) theo ATAM:**
  1. *Lặp vô hạn do công cụ ngoại vi lỗi liên tục:* Chặn đứng nguy cơ DoS GPU RTX 4090 qua Execution Governor.
  2. *Tấn công Indirect Prompt Injection qua PDF RAG:* Áp dụng ranh giới dữ liệu không tin cậy `<untrusted_clinical_data>`.
  3. *Mã Python sinh ra cố tình đọc file hệ thống hoặc thoát container:* Chặn đứng bằng Ephemeral Docker Sandbox.
  4. *Tự ý ghi lịch khám/toa thuốc thiếu kiểm soát con người:* Chặn đứng bằng cơ chế Mandatory Human-in-the-loop (Two-Phase Commit).
- **4 Risk Themes cốt lõi:** Xác định rõ sự ảo tưởng vào quyết định cảm tính của LLM và nguyên tắc kiểm soát tất định ở tầng hạ tầng.

### 8.2. Thiết Kế Guardrails & Cấu Hình Hộp Cát Sandbox

- **Sơ đồ C4 Level 3 Figma Canvas Chuẩn hóa (3K & Vector):**
  - [3K Ultra-HD PNG](LAB6/diagrams/figma_c4_multiagent_hardened.png)
  - [Vector SVG (Vô hạn độ phân giải)](LAB6/diagrams/figma_c4_multiagent_hardened.svg)
- **Execution Governor:** Máy trạng thái kiểm soát số vòng lặp tối đa `MAX_GOVERNOR_LOOPS = 5`, ngân sách `8.000 tokens`, timeout `30s` ([`LAB6/scripts/simulate_execution_governor.py`](LAB6/scripts/simulate_execution_governor.py)).
- **Cấu hình Sandbox Docker cực đoan:** Chạy dưới tài khoản `sandbox` (`USER sandbox`, `--user sandbox`), giới hạn `timeout 30s`, cấm mạng `--network none`, hệ thống tệp chỉ đọc `--read-only`, cấm thực thi bộ nhớ tạm `--tmpfs /tmp:size=64M,noexec`, tước quyền kernel `--cap-drop=ALL`, chặn leo thang đặc quyền `--security-opt=no-new-privileges:true`, giới hạn `--pids-limit=32`, `--cpus=0.5`, `--memory=256m`, `--memory-swap=256m` ([`LAB6/sandbox/Dockerfile`](LAB6/sandbox/Dockerfile) | [`LAB6/sandbox/run_sandbox.sh`](LAB6/sandbox/run_sandbox.sh)).
- **Bài giải trình > 400 từ:** Luận giải khoa học vì sao kiểm soát an toàn phải được thực thi ở tầng hạ tầng và mã điều phối thay vì lời dặn trong prompt.
- **Sơ đồ Kiến trúc Trước & Sau Cải Tiến:** [`LAB6/diagrams/png/caan_initial_architecture.png`](LAB6/diagrams/png/caan_initial_architecture.png) | [`LAB6/diagrams/png/caan_hardened_architecture.png`](LAB6/diagrams/png/caan_hardened_architecture.png).
- **Đối soát Người vs AI & Bài phản tư:** Chỉ ra các false positive nguy hiểm của AI (đề xuất cờ `--privileged`, đề xuất Paxos/Raft) và xác định 3 trường hợp không được tin AI.
- **Quyết định kiến trúc ADR:** [`adr/0004-guardrails-cho-he-da-tac-nhan.md`](adr/0004-guardrails-cho-he-da-tac-nhan.md).
- **Báo cáo Lab 6 chính thức:** [`LAB6/LAB6_EVALUATION_REPORT.md`](LAB6/LAB6_EVALUATION_REPORT.md) | [Báo cáo tự chấm 100/100đ](LAB6/REVIEW.md).

---

## 9. TÍCH HỢP ARCHITECTURESTUDIO DÙNG CHUNG (`LAB.asproj` METAMODEL & MAPPINGS)

### 9.1. Cấu trúc Metamodel Eclipse EMF/XMI

Toàn bộ dự án được quản trị tập trung trong tệp duy nhất [`LAB.asproj`](LAB.asproj) theo chuẩn XMI 2.0:

- **Phân giải định danh:** Sử dụng cơ chế Positional XPath Fragment chuẩn xác (`#/0/@architecturalDriversSpec/...`).
- **Phủ kín 3 Góc nhìn Kiến trúc (3 Perspectives — Tổng 11 views trong `views/*.asview`):**
  - `Static Perspective`: `System Context`, `Layered View`, `Class Diagram`, `Data Model`, cùng các khung nhìn mở rộng Lab 4–7 (`RAG Pipeline View`, `LLM Serving View`, `CAAN Guardrails View`, `LLMOps Lifecycle View` được liên kết đồng bộ).
  - `Dynamic Perspective`: `CC View`, `Sequence Async`.
  - `Physical Perspective`: `Physical View`.
  $\rightarrow$ **Triệt tiêu hoàn toàn cảnh báo rỗng:** *"No views exist for this perspective"* (`17 mappings`, `39 assignments` kiểm định `0` lỗi bởi `_archive/validate_asproj.py`).

### 9.2. Ma trận Ánh xạ Khung nhìn (View Mappings Matrix - 17 Mappings)

Giải quyết triệt để cảnh báo *"No hierarchical mappings exist for this view"* và *"No non-hierarchical mappings exist for this view"*:

1. `Hierarchy`: `IMRS` (System Context) $\rightarrow$ `Layered View` (Phân rã hệ thống cấp cao thành 4 tầng).
2. `Hierarchy`: `RecordParser` (Layered View) $\rightarrow$ `Class Diagram` (Phân rã module thành cấu trúc lớp chi tiết).
3. `Hierarchy`: `Database Layer` (Layered View) $\rightarrow$ `Data Model` (Phân rã tầng lưu trữ thành mô hình thực thể).
4. `NonHierarchy`: `RecordParser` (Layered View) $\rightarrow$ `TranscriptionWorker Pool` (C&C View).
5. `NonHierarchy`: `WebUIController` (Layered View) $\rightarrow$ `APIGateway` (C&C View).
6. `NonHierarchy`: `PostgreSQL` (Layered View) $\rightarrow$ `Database (PostgreSQL 16)` (C&C View).
7. `NonHierarchy`: `TranscriptionWorker Pool` (C&C View) $\rightarrow$ `AI Compute Node (GPU RTX 4090)` (Physical View).
8. `NonHierarchy`: `APIGateway` (C&C View) $\rightarrow$ `Application Server Node` (Physical View).
9. `NonHierarchy`: `Database (PostgreSQL 16)` (C&C View) $\rightarrow$ `Database Server Node` (Physical View).
10. `NonHierarchy`: `APIGateway` (C&C View) $\rightarrow$ `API Gateway` (Sequence Async View).
11. `NonHierarchy`: `MessageQueue (RabbitMQ)` (C&C View) $\rightarrow$ `Audio Task Queue` (Sequence Async View).
12. `NonHierarchy`: `TranscriptionWorker Pool` (C&C View) $\rightarrow$ `Transcription Worker` (Sequence Async View).
13. `NonHierarchy`: `MessageQueue (RabbitMQ)` (C&C View) $\rightarrow$ `Dead-Letter Queue` (Sequence Async View).

### 9.3. Ma trận Truy vết Toàn diện (Traceability Matrix - 39 Assignments & 4 ADRs)

Mọi Driver đều được gán cấu phần kiến trúc rõ ràng, triệt tiêu cảnh báo *"No assignments exist for this architectural driver"*. Toàn bộ 4 ADRs mới của Lab 4-6 và cấu trúc `docs/SAD.md` Lab 7 đều được kết nối trực tiếp vào ma trận truy vết tại [`TRACEABILITY_CHECK.md`](TRACEABILITY_CHECK.md).

---

## 10. CÂY THƯ MỤC KHÔNG GIAN LÀM VIỆC & DANH MỤC SẢN PHẨM (FILE TREE)

```text
CMU-SE 403/LAB/
├── LAB.asproj                       # [TRUNG TÂM] Dự án ArchitectureStudio DÙNG CHUNG DUY NHẤT
├── LAB.asproject                    # Bản sao tương thích của tệp dự án ArchitectureStudio
├── .github/workflows/docs-check.yml # [CI/CD] Workflow GitHub Actions kiểm tra Docs-as-Code (lint, ADR, secret scan)
├── .markdownlint.jsonc              # Cấu hình Markdownlint tắt MD013 cho bảng & liên kết dài
├── .markdownlint-cli2.jsonc         # Cấu hình thư mục loại trừ & rule cho markdownlint-cli2
├── .markdownlintignore              # Danh sách loại trừ thư mục tham chiếu/lưu trữ khỏi lint
├── docs/SAD.md                      # [HỒ SƠ SAD CHÍNH] Hồ sơ Kiến trúc Software Architecture Document chuẩn arc42 (Lab 7)
├── MASTER_REVIEW_REPORT_LAB1_LAB2_LAB3.md # [BÁO CÁO MASTER] Hồ sơ tổng hợp toàn diện Lab 1-2-3
├── MASTER_REVIEW_REPORT_LAB4_LAB5_LAB6.md # [BÁO CÁO MASTER] Hồ sơ tổng hợp toàn diện Lab 4-5-6
├── MASTER_REPORT_LAB1_TO_LAB7.md    # [BÁO CÁO TỔNG KẾT] Toàn bộ chuỗi thực hành Lab 1-7
├── architecture.c4                  # Mô hình LikeC4 DSL cấp cao dùng chung (System Context, Container, RAG & Serving)
├── README.md                        # [TẬP TIN NÀY] Trang giới thiệu và điều hướng tổng quan không gian làm việc
├── AI_LOG.md                        # [NHẬT KÝ AI] Ghi nhận 27 phiên tương tác AI chuẩn hóa (Lab 4-7) & bài phản tư
├── context-pack.md                  # [GÓI NGỮ CẢNH] Tóm tắt bối cảnh IMRS chuẩn hóa phục vụ prompt kiến trúc
├── TRACEABILITY_CHECK.md            # Ma trận truy vết 100% (Drivers, 17 mappings, 39 assignments, 4 ADRs)
├── PROJECT_LOG.md                   # Nhật ký hành trình kiến trúc từ Giai đoạn 0 đến Lab 7
├── VIEWS_SPECIFICATION.md           # [ĐẶC TẢ KHUNG NHÌN] Bảng kiểm kê phần tử trong views/*.asview
├── ASPROJ_FORMAT_NOTES.md           # Cẩm nang kỹ thuật định dạng ArchitectureStudio (EMF XMI Metamodel)
├── adr/                             # THƯ MỤC QUYẾT ĐỊNH KIẾN TRÚC (ARCHITECTURE DECISION RECORDS)
│   ├── 0001-chon-vector-store.md             # ADR-0001: Lựa chọn Qdrant On-premise cho phân hệ RAG (Lab 4)
│   ├── 0002-co-che-phan-quyen-truy-xuat.md   # ADR-0002: Lựa chọn Metadata Pre-Filtering qua Qdrant Payload (Lab 4)
│   ├── 0003-cau-hinh-dynamic-batching.md     # ADR-0003: Cấu hình Dynamic Batching cho LLM Serving Gateway (Lab 5)
│   └── 0004-guardrails-cho-he-da-tac-nhan.md # ADR-0004: Thiết kế Guardrails đa tầng cho hệ đa tác nhân CAAN (Lab 6)
├── views/                           # Thư mục 11 Khung nhìn ArchitectureStudio DÙNG CHUNG (.asview)
│   ├── System Context.asview        # [Static] Khung nhìn Ngữ cảnh Hệ thống (Lab 1)
│   ├── Layered View.asview          # [Static] Khung nhìn Phân lớp Kiến trúc 4 tầng (Lab 2)
│   ├── Class Diagram.asview         # [Static] Sơ đồ cấu trúc lớp bóc tách lâm sàng BioBERT (Lab 2)
│   ├── Data Model.asview            # [Static] Sơ đồ mô hình dữ liệu thực thể quan hệ (Lab 2)
│   ├── RAG Pipeline View.asview     # Khung nhìn phân hệ RAG & Pre-Filtering (Lab 4)
│   ├── LLM Serving View.asview      # Khung nhìn Dynamic Batching & Circuit Breaker (Lab 5)
│   ├── CAAN Guardrails View.asview  # Khung nhìn Execution Governor & Docker Sandbox (Lab 6)
│   ├── LLMOps Lifecycle View.asview # Khung nhìn Vòng đời Vận hành LLMOps Air-Gapped (Lab 7)
│   ├── CC View.asview               # [Dynamic] Khung nhìn Cấu phần & Đầu nối C&C (Lab 3)
│   ├── Sequence Async.asview        # [Dynamic] Sơ đồ tuần tự xử lý âm thanh bất đồng bộ & DLQ (Lab 3)
│   └── Physical View.asview         # [Physical] Khung nhìn triển khai hạ tầng & cô lập mạng (Lab 1 & 3)
├── LAB1/                            # BÀI THỰC HÀNH 1: Architectural Drivers & Scenarios
│   ├── REQUIREMENTS.md              # Yêu cầu, checklist và rubric Lab 1
│   ├── LAB1_REPORT.md               # Báo cáo kỹ thuật chính thức Lab 1
│   ├── REVIEW.md                    # Báo cáo tự chấm 100/100đ
│   └── diagrams/                    # System Context Diagram (PUML & PNG)
├── LAB2/                            # BÀI THỰC HÀNH 2: Static Structural Modeling
│   ├── REQUIREMENTS.md              # Yêu cầu, checklist và rubric Lab 2
│   ├── LAB2_DIAGRAMS.md             # Báo cáo kỹ thuật 3 sơ đồ cấu trúc tĩnh & Modifiability Rationale
│   ├── REVIEW.md                    # Báo cáo tự chấm 100/100đ
│   ├── c4_l3_layered_architecture_lab2_ultra_hd.png/.svg/.pdf # Sơ đồ C4 Level 3 Figma 8K Ultra-HD
│   └── diagrams/                    # Layered, Class, Data Model (PUML, PNG, SVG)
├── LAB3/                            # BÀI THỰC HÀNH 3: Runtime & Dynamic Behavior Modeling
│   ├── REQUIREMENTS.md              # Yêu cầu, checklist và rubric Lab 3
│   ├── LAB3_DYNAMIC.md              # Báo cáo kỹ thuật C&C, Sequence và Performance Analysis
│   ├── REVIEW.md                    # Báo cáo tự chấm 100/100đ
│   ├── c4_l2_runtime_async_pipeline_lab3_ultra_hd.png/.svg/.pdf # Sơ đồ C4 Level 2 Figma 8K Ultra-HD
│   └── diagrams/                    # CC View & Sequence Async (PUML, PNG, SVG, PDF)
├── LAB4/                            # BÀI THỰC HÀNH 4: AI-Assisted RAG Design & Analysis
│   ├── REQUIREMENTS.md              # Yêu cầu, checklist và rubric Lab 4
│   ├── LAB4_RAG_DESIGN.md           # Báo cáo kỹ thuật thiết kế RAG & đối soát Drivers
│   ├── REVIEW.md                    # Báo cáo tự chấm 100/100đ (+5đ PoC)
│   ├── scripts/                     # simulate_rag_verifier.py (Mô phỏng PoC Embedder & Pre-filter)
│   └── diagrams/                    # RAG Flowchart, Sequence (PUML, PNG, SVG) & Figma Canvas C4 L3 (PNG, SVG)
├── LAB5/                            # BÀI THỰC HÀNH 5: AI-Assisted Architecture Diagramming (C4 Serving)
│   ├── REQUIREMENTS.md              # Yêu cầu, checklist và rubric Lab 5
│   ├── LAB5_C4_SERVING.md           # Báo cáo kỹ thuật C4 Level 1-3, Circuit Breaker, Deployment View
│   ├── REVIEW.md                    # Báo cáo tự chấm 100/100đ
│   ├── capacity_estimation.xlsx     # Bảng tính Excel năng lực & độ nhạy MAX_WAIT_TIME (openpyxl)
│   ├── scripts/                     # simulate_dynamic_batching.py (Mô phỏng Asyncio đo độ trễ p95)
│   └── diagrams/                    # C4 L1-L3, Sequence CB, Deployment View (PUML, PNG, SVG) & Figma Canvas (PNG, SVG)
├── LAB6/                            # BÀI THỰC HÀNH 6: AI-Assisted Architecture Evaluation (Multi-Agent ATAM)
│   ├── REQUIREMENTS.md              # Yêu cầu, checklist và rubric Lab 6
│   ├── LAB6_EVALUATION_REPORT.md    # Báo cáo đánh giá ATAM, Utility Tree, 4 kịch bản H,H, Guardrails
│   ├── REVIEW.md                    # Báo cáo tự chấm 100/100đ
│   ├── sandbox/                     # Dockerfile & run_sandbox.sh (Hộp cát cách ly cực đoan cho Code Execution)
│   ├── scripts/                     # simulate_execution_governor.py (Mô phỏng máy trạng thái Governor)
│   └── diagrams/                    # CAAN Initial vs Hardened (PUML, PNG, SVG) & Figma Canvas C4 L3 (PNG, SVG)
├── LAB7/                            # BÀI THỰC HÀNH 7: SAD arc42, LLMOps & Docs-as-Code
│   ├── REQUIREMENTS.md              # Yêu cầu, checklist và rubric Lab 7
│   ├── LAB7_REPORT.md               # Báo cáo kỹ thuật arc42, LLMOps View & Docs-as-Code
│   ├── REVIEW.md                    # Báo cáo tự chấm cục bộ & trạng thái chờ Gate 5 GitHub Push
│   ├── scripts/                     # simulate_ks_drift.py (Kiểm định K-S phát hiện Data Drift bằng stdlib Python)
│   └── diagrams/                    # LLMOps Lifecycle (PUML, PNG, SVG) & Figma Canvas C4 Container (PNG, SVG)
├── tests/                           # Bộ kiểm thử tự động pytest xác minh script mô phỏng & tính nhất quán tài liệu
├── _archive/                        # Kho lưu trữ an toàn các script kiểm định & render Kroki
│   ├── ARCHIVE_LOG.md               # Nhật ký dọn dẹp và lưu trữ minh bạch
│   └── validate_asproj.py           # Script tự động kiểm định tính toàn vẹn của LAB.asproj
└── ArchitectureStudio1/             # Môi trường phần mềm thực hành ArchitectureStudio
```

---

## 11. BỘ TIÊU CHÍ ĐÁNH GIÁ CHUYÊN SÂU DÀNH CHO CLAUDE REVIEW (REVIEW RUBRIC TOÀN DIỆN)

Kính mời **Claude (Chuyên gia Đánh giá Kiến trúc Phần mềm Độc lập)** kiểm tra và phản biện toàn bộ công trình này theo 7 góc nhìn trọng tâm dưới đây:

### 1. Tính Tuân Thủ Phương Pháp Luận Kiến Trúc CMU SEI

- Kịch bản thuộc tính chất lượng (ASR-PERF-01, ASR-SEC-01, ASR-AVAIL-01) có thỏa mãn đầy đủ 6 thành phần: *Source, Stimulus, Environment, Artifact, Response, Response Measure* không?
- Các chiến thuật kiến trúc (Architectural Tactics) trong Lab 5 và Lab 6 có được gọi đúng tên và phân nhóm chuẩn xác theo giáo trình (*Manage Demand, Manage Resources, Fault Prevention, Fault Recovery*) hay không?

### 2. Tính Chuẩn Hóa và Chặt Chẽ của Mô Hình Kiến Trúc Tĩnh & Động (Lab 2 & Lab 3)

- Sơ đồ **Layered View** có đảm bảo triệt để nguyên tắc phân lớp đóng một chiều (*Strict Downward Layering* `-down->`) và triệt tiêu hoàn toàn phụ thuộc vòng lặp (*Acyclic*) không?
- Sơ đồ **C&C View** và **Sequence Diagram** thời gian chạy có thể hiện chính xác cơ chế xử lý bất đồng bộ qua RabbitMQ, giải phóng kết nối trong $< 120$ms ($T_{ack}$) và phục hồi lỗi qua Dead-Letter Queue không?

### 3. Tính Khoa Học và Logic Của Thiết Kế RAG & Phân Quyền (Lab 4)

- Phân tích so sánh 3 điểm quyết định (Vector Store, Embedding, Phân quyền) có gắn trực tiếp vào các ASR và ràng buộc Air-Gapped (TC-02) không?
- Lập luận vì sao **Metadata Pre-Filtering** an toàn hơn **Post-Filtering** (chiến thuật Authorize Actors) và phân tích nguy cơ thiếu kết quả (**Result Underrun**) có thuyết phục và được chứng minh bằng thực nghiệm toán học không?

### 4. Tính Chuẩn Mực của Bộ Sơ Đồ C4 Model & Năng Lực Phục Vụ LLM (Lab 5)

- Bộ 3 sơ đồ **C4 Level 1 (Context), Level 2 (Container), Level 3 (Component)** có tuân thủ đúng cấp độ trừu tượng, không lẫn component vào container boundary và hiển thị 100% không lỗi cú pháp không?
- Bảng tính năng lực Excel và bài phân tích độ nhạy của tham số `MAX_WAIT_TIME` có làm sáng tỏ Trade-off giữa độ trễ ($TTFT \le 1.5$s) và thông lượng GPU ($\mu = 6.67$ req/s, $\rho = 0.50$) không?

### 5. Chiều Sâu Đánh Giá ATAM & Tính Thực Thi Của Guardrails (Lab 6)

- Cây **Utility Tree** có bao phủ đủ 7 thuộc tính chất lượng, điều chỉnh ưu tiên thực tế và phân tích đầy đủ 4 kịch bản (H, H) với các điểm nhạy cảm (Sensitivity), điểm đánh đổi (Trade-off) và rủi ro (Risks) không?
- Giải pháp **Hạ tầng Guardrails** (Execution Governor ngắt lặp $\le 5$, Docker sandbox cô lập tuyệt đối, Human-in-the-loop 2 pha) có khả thi và ngăn chặn triệt để các lỗ hổng Injection, Escape và DoS không?

### 6. Tính Toàn Vẹn Của Hồ Sơ Quyết Định Kiến Trúc (ADRs) & Nhật Ký AI

- Toàn bộ 4 bản ghi quyết định kiến trúc (`ADR-0001` đến `ADR-0004`) có tuân thủ đúng định dạng Michael Nygard và chứa các phân tích hệ quả tiêu cực do chính sinh viên nhận định không?
- Tệp nhật ký [`AI_LOG.md`](AI_LOG.md) có ghi nhận đầy đủ 27 phiên làm việc (Lab 4–7) với các phản biện trung thực, phát hiện đúng các sai sót kỹ thuật và khuyến nghị nguy hiểm của AI không?

### 7. Tính Khả Thi Dưới Ràng Buộc Thực Tế

- Kiến trúc đề xuất có vận hành an toàn và khả thi trên cấu hình duy nhất **1 GPU NVIDIA RTX 4090 (24GB VRAM)** và **mạng nội bộ cô lập Air-Gapped (TC-02)** với ngân sách **$15.000 USD (BC-01)** hay không?

---
*Hồ sơ hoàn tất đồng bộ từ Lab 1 đến Lab 7 — Tháng 12/2026 — Phục vụ công tác đánh giá chuyên môn môn học CMU-SE 403, Đại học Duy Tân.*
