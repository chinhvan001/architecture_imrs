# TÀI LIỆU ĐẶC TẢ ĐỊNH DẠNG ARCHITECTURESTUDIO (ASPROJ_FORMAT_NOTES.md)

**Môn học:** CMU-SE 403 - Kiến trúc và Thiết kế phần mềm (ĐH Duy Tân)  
**Tác giả:** Trợ lý kỹ thuật AI Antigravity  
**Nguồn gốc định dạng:** Trích xuất trực tiếp từ Metamodel chuẩn Eclipse EMF `model/ArchitectureStudio.ecore` trong tệp `plugins/architecturestudio.project_1.0.0.jar` và mã nguồn phân tích bytecode của `DocumentExporter.class` & `DocxDocumentExporterFormat.class`.

---

## 1. CẤU TRÚC GỐC VÀ CƠ CHẾ ĐỊNH DANH (ROOT STRUCTURE & URI FRAGMENTS)

### 1.1. Tệp Dự Án `LAB.asproj`

Tệp `.asproj` là một tài liệu chuẩn **XMI 2.0 (XML Metadata Interchange)** của Eclipse Modeling Framework (EMF).

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xmi:XMI xmi:version="2.0" xmlns:xmi="http://www.omg.org/XMI" xmlns:model="http://architecturestudio_project_model/1.0">
  <model:ArchitectureStudioProject name="LAB" viewLocation="views" typeRepositoryLocation="images">
    <architecturalDriversSpec>...</architecturalDriversSpec>
    <folderContainer>...</folderContainer>
    <mappingContainer>...</mappingContainer>
    <assignmentContainer>...</assignmentContainer>
  </model:ArchitectureStudioProject>
  <model:TypeRepository name="CUSTOM">...</model:TypeRepository>
</xmi:XMI>
```

- Phần tử gốc: `<xmi:XMI>` chứa 2 đối tượng con cấp cao:
  - Vị trí `#/0`: `model:ArchitectureStudioProject`
  - Vị trí `#/1`: `model:TypeRepository`
- **Cơ chế phân giải URI Fragment trong EMF:**
  Vì các thuộc tính `id` không khai báo cờ `iD="true"` trong Ecore metamodel, EMF sử dụng cơ chế **đường dẫn chỉ mục cấu trúc (Structural Positional XPath Fragment)**:
  - Ca sử dụng thứ $n$ trong `useCaseContainer`: `#/0/@architecturalDriversSpec/@useCaseContainer/@useCases.n`
  - Kịch bản chất lượng thứ $n$: `#/0/@architecturalDriversSpec/@qualityAttributeContainer/@qualityAttributes.n`
  - Ràng buộc kinh doanh thứ $n$: `#/0/@architecturalDriversSpec/@businessConstraintContainer/@businessConstraints.n`
  - Ràng buộc kỹ thuật thứ $n$: `#/0/@architecturalDriversSpec/@technicalConstraintContainer/@technicalConstraints.n`

---

## 2. CẤU TRÚC TỆP KHUNG NHÌN `views/*.asview`

Mỗi tệp `.asview` đại diện cho một bản vẽ trực quan trong ArchitectureStudio:

- Phần tử gốc: `<xmi:XMI>` chứa 2 gốc độc lập:
  - Vị trí `#/0`: `<model:View>` (chứa dữ liệu ngữ nghĩa của bản vẽ: các Element, Group, Relationship).
  - Vị trí `#/1`: `<notation:Diagram>` (chứa dữ liệu hiển thị hình học Eclipse GMF: tọa độ x, y, width, height, đường nối bendpoints).
- Trong `<model:View>`:
  - Thuộc tính `rationale`: Đoạn văn bản thuyết minh lý do kiến trúc của khung nhìn.
  - Các phần tử con `<viewItems>` có các kiểu kế thừa từ `ViewItem`:
    1. `model:Element`: Thành phần kiến trúc thực thi (`name`, `responsibilities`, `group`, `sRelationships`, `tRelationships`, `elementType`).
    2. `model:Group`: Nhóm bao bọc các thành phần (ví dụ ranh giới mạng, ranh giới phân lớp).
    3. `model:Relationship`: Đường nối quan hệ giữa hai phần tử (`source`, `target`, `relationshipType`).
  - Phần tử con `<viewInfo>`: Trỏ ngược về tệp dự án chứa view này:
    `<viewInfo href="../LAB.asproj#/0/@folderContainer/@folders.0/@viewInfos.0"/>`

---

## 3. CƠ CHẾ GẮN KẾT KHUNG NHÌN VÀ PERSPECTIVES (`folderContainer`)

Trong `LAB.asproj`, cây thư mục quản lý khung nhìn được định nghĩa trong `folderContainer`:

```xml
<folderContainer>
  <!-- Static Perspective (Thư mục không có thuộc tính perspective) -->
  <folders>
    <viewInfos title="System Context">
      <view href="views/System%20Context.asview#/0"/>
    </viewInfos>
    <viewInfos title="Layered View">
      <view href="views/Layered%20View.asview#/0"/>
    </viewInfos>
  </folders>
  <!-- Dynamic Perspective (Process / Runtime Architecture) -->
  <folders perspective="Dynamic">
    <viewInfos title="C&amp;C View">
      <view href="views/CC%20View.asview#/0"/>
    </viewInfos>
  </folders>
  <!-- Physical Perspective (Deployment Architecture) -->
  <folders perspective="Physical">
    <viewInfos title="Physical View">
      <view href="views/Physical%20View.asview#/0"/>
    </viewInfos>
  </folders>
</folderContainer>
```

> [!NOTE]
> Khi xuất tài liệu từ ArchitectureStudio, nếu một perspective không có bất kỳ `viewInfos` nào, hệ thống sẽ xuất dòng thông báo: *"No views exist for this perspective"*. Do đó, việc khai báo đủ view cho cả 3 perspective (Static, Dynamic, Physical) là điều kiện tiên quyết để tài liệu xuất bản đầy đủ 100%.

---

## 4. CẤU TRÚC LIÊN KẾT MAPPINGS (`mappingContainer`)

Theo Ecore Metamodel `ArchitectureStudio.ecore`:

- Lớp `MappingContainer` chứa danh sách các phần tử `<mappings>`.
- Lớp `Mapping` kế thừa từ `Assignable`:
  - `rationale`: Chuỗi lý do giải thích ánh xạ.
  - `type`: Enum `MappingType` gồm 2 giá trị: `Hierarchy` hoặc `NonHierarchy`.
  - `source`: Trỏ tới một đối tượng `Mappable` (Element, Group, Relationship, hoặc View).
  - `target`: Trỏ tới một đối tượng `Mappable`.

### Các Ràng Buộc Kiểm Tra (Validation Constraints) Trích Xuất Từ Bytecode

1. **`MappingSameViewConstraint`:** `source` và `target` của một Mapping **tuyệt đối không được nằm trong cùng một View**.
2. **`MappingHierarchyConstraint`:** Nếu `type="Hierarchy"`, đối tượng `target` **bắt buộc phải là một View** (`views/*.asview#/0`).
3. **`DecompositionConstraint`:** Phân rã phân cấp (`Hierarchy`) từ một phần tử sang một View chỉ được phép thực hiện giữa các view trong **cùng một Perspective** (ví dụ từ phần tử `IMRS` trong `System Context` tĩnh sang `Layered View` tĩnh).
4. **`NonHierarchy` Mapping:** Dùng để ánh xạ tương đương giữa các thành phần ở các góc nhìn khác nhau (ví dụ: `RecordParser` trong `Layered View` tĩnh ánh xạ sang `TranscriptionWorker` trong `C&C View` động; hoặc `Database` sang máy chủ vật lý `Database Node`).

**Ví dụ khai báo Mapping chuẩn XMI (Bắt buộc dùng child elements với `xsi:type`):**

```xml
<mappingContainer>
  <!-- Hierarchical Mapping: Phân rã hệ thống IMRS cấp cao thành Kiến trúc phân lớp 4 tầng -->
  <mappings type="Hierarchy" rationale="Hệ thống IMRS cấp cao trong System Context được phân rã thành kiến trúc phân lớp 4 tầng chi tiết trong Layered View.">
    <source xsi:type="model:Element" href="views/System%20Context.asview#/0/@viewItems.3"/>
    <target xsi:type="model:View" href="views/Layered%20View.asview#/0"/>
  </mappings>
            
  <!-- Non-Hierarchical Mapping: Chú ý enum literal bắt buộc là 'Non Hierarchy' (có dấu cách) -->
  <mappings type="Non Hierarchy" rationale="Thành phần nghiệp vụ tĩnh RecordParser được hiện thực hóa ở runtime bởi TranscriptionWorker Pool giải mã âm thanh Whisper.">
    <source xsi:type="model:Element" href="views/Layered%20View.asview#/0/@viewItems.2"/>
    <target xsi:type="model:Element" href="views/CC%20View.asview#/0/@viewItems.3"/>
  </mappings>
</mappingContainer>
```

> [!CAUTION]
> **Quy tắc sống còn của EMF XMI Parser đối với Mapping:**
>
> 1. `type`: Phải là `"Non Hierarchy"` (có khoảng trắng), KHÔNG dùng `"NonHierarchy"`. Ecore Literal quy định `literal="Non Hierarchy"`.
> 2. `source` và `target`: Ecore khai báo kiểu là interface abstract `Mappable`. Vì EMF không thể khởi tạo interface, KHÔNG ĐƯỢC dùng dạng thuộc tính `source="..." target="..."` (sẽ gây lỗi `IllegalArgumentException: The class 'Mappable' is not a valid classifier`). Bắt buộc dùng thẻ con kèm `xsi:type="model:Element"` hoặc `xsi:type="model:View"`.

---

## 5. CẤU TRÚC MA TRẬN TRUY VẾT (`assignmentContainer` & TRACEABILITY MATRIX)

Theo Ecore Metamodel:

- Lớp `AssignmentContainer` chứa danh sách `<assignments>`.
- Lớp `Assignment`:
  - `rationale`: Chuỗi lý giải vì sao yêu cầu/thuộc tính này được thỏa mãn bởi thành phần thiết kế.
  - `architecturalDriver`: Tham chiếu 1-1 tới một đối tượng `ArchitecturalDriver` (UseCase, QualityAttributeScenario, BusinessConstraint, TechnicalConstraint).
  - `assignTo`: Tham chiếu 1-1 tới một đối tượng `Assignable` (ViewItem, Element, Group, Relationship, hoặc Mapping).

**Ví dụ khai báo Assignment chuẩn XMI (Bắt buộc dùng child elements với `xsi:type`):**

```xml
<assignmentContainer>
  <!-- Gán UseCase UC01 vào WebUIController -->
  <assignments rationale="WebUIController tiếp nhận tải lên tệp bệnh án phi cấu trúc từ trình duyệt bác sĩ.">
    <assignTo xsi:type="model:Element" href="views/Layered%20View.asview#/0/@viewItems.0"/>
    <architecturalDriver xsi:type="model:UseCase" href="#/0/@architecturalDriversSpec/@useCaseContainer/@useCases.0"/>
  </assignments>
               
  <!-- Gán Thuộc tính chất lượng ASR-PERF-01 vào MessageQueue -->
  <assignments rationale="RabbitMQ cung cấp cơ chế đệm bất đồng bộ, giải phóng thread cho bác sĩ trong &lt; 120ms.">
    <assignTo xsi:type="model:Element" href="views/CC%20View.asview#/0/@viewItems.2"/>
    <architecturalDriver xsi:type="model:QualityAttributeScenario" href="#/0/@architecturalDriversSpec/@qualityAttributeContainer/@qualityAttributes.0"/>
  </assignments>
</assignmentContainer>
```

> [!CAUTION]
> **Quy tắc sống còn của EMF XMI Parser đối với Assignment:**
> Tương tự Mapping, `assignTo` (kiểu `Assignable`) và `architecturalDriver` (kiểu `ArchitecturalDriver`) là các interface/abstract class. Bắt buộc phải khai báo bằng thẻ con `<assignTo xsi:type="model:Element" href="..."/>` và `<architecturalDriver xsi:type="model:UseCase" href="..."/>` để EMF phân giải đúng class concrete, tránh văng lỗi `Invalid project file`.
Khi xuất tài liệu DOCX, `DocumentExporter` sẽ duyệt qua từng Architectural Driver, gọi `asListAssignments(driver)` và kết xuất bảng ma trận truy vết đầy đủ, triệt tiêu 100% dòng thông báo rỗng *"No assignments exist for this architectural driver"*.
