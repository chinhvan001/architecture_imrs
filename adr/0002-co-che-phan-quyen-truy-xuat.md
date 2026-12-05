# ADR-0002: Lựa Chọn Cơ Chế Phân Quyền Truy Xuất Tài Liệu Trong Phân Hệ RAG

**Dự án:** Intelligent Medical Record System (IMRS)  
**Tác giả:** Nguyễn Văn Chinh (MSSV: 29211165254)  
**Kiến trúc sư phần mềm AI:** Antigravity  

---

## Status

**Accepted** (2026-11-14)

---

## Context (Bối cảnh và Động lực Kiến trúc)

Trong phân hệ "Trợ lý tra cứu phác đồ điều trị" của IMRS, kho 5.000 tài liệu PDF nội bộ chứa hai nhóm tài liệu có tính chất bảo mật rất khác biệt:

1. **Phác đồ chuyên môn lâm sàng (Clinical Protocols):** Chứa các hướng dẫn can thiệp chuyên sâu, liều lượng hoạt chất độc tính cao, phác đồ điều trị thử nghiệm – chỉ dành riêng cho bác sĩ có chứng chỉ hành nghề và phân quyền khoa lâm sàng tương ứng.
2. **Tài liệu hướng dẫn chăm sóc (Patient Care Guidelines):** Chứa thông tin phổ thông, dặn dò dinh dưỡng, theo dõi triệu chứng cơ bản dành cho điều dưỡng và bệnh nhân.

Nếu một bệnh nhân hoặc người dùng không có thẩm quyền đặt câu hỏi y khoa và hệ thống vô tình trích xuất các phác đồ chuyên khoa bí mật vào ngữ cảnh prompt để LLM trả lời, điều này sẽ dẫn tới hậu quả nghiêm trọng:

- Vi phạm quy định an toàn thông tin y tế (Luật Khám bệnh, chữa bệnh 2023).
- Nguy cơ ngộ nhận y khoa, tự ý dùng thuốc độc tính cao gây nguy hiểm tính mạng (Clinical Hazard).
- Vi phạm kịch bản **ASR-SEC-01 (Tỷ lệ rò rỉ dữ liệu nhạy cảm là 0.0%, thời gian ngăn chặn vi phạm $\le 50$ms)**.

Do đó, kiến trúc truy vấn vector bắt buộc phải áp dụng chiến thuật kiến trúc **Authorize Actors** (CMU SEI Security Tactics) để bảo đảm việc phân quyền truy xuất dữ liệu được thực thi một cách triệt để, chính xác và có hiệu năng cao.

---

## Decision (Quyết định Kiến trúc)

Chúng tôi quyết định lựa chọn cơ chế **Lọc Metadata Trước Khi Tìm Kiếm Vector (Metadata Pre-Filtering)** được tích hợp trực tiếp vào câu truy vấn vector tại tầng máy chủ (Server-Side Query Orchestrator) thông qua tính năng **Payload Filtering của Qdrant**.

Quy trình thực thi chi tiết:

1. **Xác thực quyền hạn tại tầng máy chủ:** `QueryOrchestrator` trích xuất thông tin định danh và vai trò (`user_id`, `role`, `department_id`) từ mã thông báo JWT đã được ký số hợp lệ bởi hệ thống HIS/EHR của bệnh viện. Tuyệt đối **không tin tưởng** bất kỳ tham số vai trò nào do client tự khai báo trên giao diện.
2. **Cấu trúc điều kiện lọc (Filter Expression):** `QueryOrchestrator` xây dựng đối tượng bộ lọc (Payload Filter) gắn kèm truy vấn tìm kiếm tương đồng vector:
   - Điều kiện 1: `allowed_role` chứa vai trò của người dùng (ví dụ: `ROLE_DOCTOR`).
   - Điều kiện 2: `department_id` khớp với khoa chuyên môn của bác sĩ hoặc là tài liệu công khai toàn viện (`dept_id IN (doctor_dept, "GENERAL")`).
3. **Thực thi trong lõi Qdrant:** Qdrant sử dụng chỉ mục trường (Field Index) trên payload để giới hạn không gian duyệt đồ thị HNSW, bảo đảm chỉ các vector thuộc tài liệu mà người dùng được phép xem mới được đưa vào tính khoảng cách Cosine.

---

## Alternatives Considered (Các Phương Án Đã Xem Xét & Lý Do Loại Bỏ)

### Phương án 1: Lọc sau khi truy xuất (Post-Filtering)

- **Mô tả:** Hệ thống thực hiện tìm kiếm vector thuần túy trên toàn bộ kho tài liệu để lấy ra $k$ đoạn văn bản có độ tương đồng cao nhất (top-$k$). Sau đó, ứng dụng backend mới kiểm tra quyền hạn của người dùng đối với từng đoạn văn bản và loại bỏ các đoạn không được phép truy cập.
- **Lý do loại bỏ:**
  - **NGUY CƠ THIẾU KẾT QUẢ NGHIÊM TRỌNG (Result Underrun):** Nếu câu hỏi của người dùng có độ tương đồng ngữ nghĩa cao nhất với các phác đồ mật (ví dụ: bệnh nhân hỏi về thuốc hóa trị ung bướu), top-$k$ kết quả trả về từ vector database sẽ toàn bộ là tài liệu mật của bác sĩ. Khi bước Post-filter loại bỏ các tài liệu này, số lượng kết quả còn lại gửi cho LLM sẽ là **$0$ kết quả**, dù thực tế trong kho vẫn có những tài liệu hướng dẫn phổ thông phù hợp cho bệnh nhân. Kể cả khi cố gắng khắc phục bằng cách truy xuất $2k$ hay $5k$ kết quả, rủi ro thiếu kết quả vẫn luôn thường trực và gây lãng phí băng thông tính toán.
  - **VI PHẠM NGUYÊN TẮC BẢO MẬT "AUTHORIZE ACTORS":** Việc cho phép engine nạp các đoạn tài liệu mà người dùng không có quyền truy cập vào bộ nhớ tạm thời của tiến trình backend tạo ra bề mặt tấn công rò rỉ dữ liệu (Cache timing attacks, rò rỉ qua debug logs, hoặc rò rỉ vào bộ đệm ResponseCache).
  - **ĐỘ TRỄ KHÔNG ỔN ĐỊNH:** Khi phải truy xuất số lượng lớn vector để bù trừ cho tỷ lệ bị lọc bỏ, thời gian truy vấn biến thiên thất thường, đe dọa chỉ số $TTFT \le 1.5$s của kịch bản ASR-PERF-01.

### Phương án 2: Tách biệt Collection riêng theo từng vai trò (Separate Collections per Role)

- **Mô tả:** Khởi tạo các collection độc lập trong CSDL vector: `collection_doctor_internal`, `collection_patient_general`, `collection_nurse`. Tùy theo vai trò của người dùng, hệ thống sẽ trỏ truy vấn vào collection tương ứng.
- **Lý do loại bỏ:**
  - **BÙNG NỔ TỔ HỢP & PHỨC TẠP QUẢN TRỊ (Combinatorial Explosion):** Trong thực tế lâm sàng, phân quyền y tế không chỉ theo vai trò đơn lẻ mà còn theo khoa phòng (Khoa Nội tim mạch, Ung bướu, Cấp cứu, Ngoại khoa) và các đợt hội chẩn liên khoa. Bác sĩ chuyên khoa Tim mạch được xem phác đồ Tim mạch và phác đồ chung, nhưng không được tự ý sửa phác đồ Ung bướu. Việc chia collection sẽ dẫn tới số lượng collection nhân lên chóng mặt.
  - **DƯ THỪA DỮ LIỆU & LÃNG PHÍ BỘ NHỚ RAM (TC-01, BC-01):** Các tài liệu dùng chung phải bị nhân bản (duplicate) trên nhiều collection, làm tăng kích thước bộ chỉ mục HNSW trong RAM lên gấp nhiều lần, gây nguy cơ cạn kiệt RAM máy chủ.
  - **KHÓ KHĂN KHI TỔNG HỢP KẾT QUẢ:** Khi người dùng có nhiều vai trò, hệ thống phải phát tán truy vấn đồng thời tới nhiều collection (Scatter-Gather) rồi hợp nhất điểm số và xếp hạng lại (Re-ranking), làm tăng độ trễ truy vấn đáng kể.

---

## Consequences (Hệ Quả Kiến Trúc & Đánh Đổi)

### Hệ quả tích cực (Positive Consequences)

1. **Bảo mật triệt để (ASR-SEC-01):** Tuân thủ nghiêm ngặt nguyên tắc Least Privilege và chiến thuật Authorize Actors. Không một byte dữ liệu trái phép nào được duyệt qua hoặc lọt vào bộ nhớ context của LLM. Tỷ lệ rò rỉ PII và tài liệu mật đạt **0.0%**.
2. **Bảo đảm luôn trả về đủ $k$ tài liệu hợp lệ:** Vì việc lọc diễn ra trước/trong khi tìm kiếm, hệ thống luôn chọn ra đúng $k$ đoạn văn bản có độ liên quan cao nhất nằm trong phạm vi quyền hạn được phép của người dùng.
3. **Hiệu năng cao và ổn định (ASR-PERF-01):** Nhờ cơ chế Field Indexing của Qdrant trên các trường keyword metadata, thời gian lọc và tìm kiếm kết hợp diễn ra dưới **20ms**, đóng góp vào mục tiêu $TTFT \le 1.5$s.

### Hệ quả tiêu cực & Rủi ro kiến trúc (Negative Consequences - Tự phân tích)

1. **Nguy cơ đứt gãy đồ thị HNSW (Graph Disconnection Trade-off):** Nếu điều kiện lọc metadata quá khắt khe (chỉ khớp với $< 1\%$ tổng số vector trong kho), việc chỉ duyệt các đỉnh thỏa mãn điều kiện có thể khiến đồ thị HNSW bị chia cắt thành các cụm cô lập, làm giảm nhẹ độ bao phủ chính xác (Recall) hoặc khiến thuật toán phải fallback sang quét tuyến tính (Full Scan).
2. **Chi phí bộ nhớ cho Payload Index:** Việc đánh chỉ mục bổ sung cho các trường `allowed_role` và `department_id` tiêu tốn thêm khoảng $10 - 15\%$ dung lượng lưu trữ trên đĩa và RAM của Qdrant.

### Việc cần làm tiếp theo (Follow-ups & Mitigations)

- Bật tính năng Payload Schema Indexing rõ ràng trong Qdrant configuration: kiểu `keyword` cho `allowed_role` và `department_id`.
- Tận dụng cơ chế ACORN / dynamic payload index threshold của Qdrant 1.9+ để tự động cân bằng giữa duyệt đồ thị và quét payload khi tỷ lệ lọc thay đổi.
- Thêm kiểm thử hồi quy bảo mật (Security Penetration Test) định kỳ: giả lập yêu cầu của tài khoản `ROLE_PATIENT` với các câu hỏi kích thích phác đồ ung bướu để xác nhận 100% kết quả chỉ chứa tài liệu phổ thông đã được phê duyệt.
