# Biểu đồ Use Case - Hệ thống AI Chatbox với RAG

## Tổng quan

Tài liệu này mô tả các use case của hệ thống AI Chatbox sử dụng RAG (Retrieval-Augmented Generation) để tư vấn sản phẩm.

## Các Actor

### 1. Người dùng (User)
- Người sử dụng hệ thống chat để tương tác với AI
- Gửi câu hỏi và nhận phản hồi từ hệ thống

### 2. Quản trị viên (Administrator)
- Quản lý dữ liệu sản phẩm
- Thực hiện training/embedding dữ liệu

---

## Danh sách Use Case

### Package: Chức năng Chat

#### UC-01: Gửi tin nhắn (Send Message)
- **Mô tả**: Người dùng gửi câu hỏi/ tin nhắn vào hệ thống chat
- **Actor**: Người dùng
- **Điều kiện tiên quyết**: Hệ thống đã được khởi động, kết nối mạng ổn định
- **Luồng chính**:
  1. Người dùng nhập câu hỏi vào ô nhập liệu
  2. Nhấn nút "Send" hoặc Enter
  3. Hệ thống nhận tin nhắn
  4. Hệ thống hiển thị tin nhắn của người dùng
  5. Hệ thống bắt đầu xử lý (include UC-05, UC-09)
- **Kết quả**: Tin nhắn được gửi và hiển thị trong giao diện chat

#### UC-02: Nhận phản hồi từ AI (Receive AI Response)
- **Mô tả**: Người dùng nhận phản hồi từ AI qua streaming
- **Actor**: Người dùng
- **Điều kiện tiên quyết**: UC-01 đã hoàn thành
- **Luồng chính**:
  1. Hệ thống xử lý câu hỏi (UC-09, UC-10)
  2. Hệ thống stream phản hồi (UC-11)
  3. Người dùng nhận phản hồi theo thời gian thực
  4. Hiển thị phản hồi trong giao diện chat
- **Kết quả**: Phản hồi từ AI được hiển thị đầy đủ

#### UC-03: Xem lịch sử chat (View Chat History)
- **Mô tả**: Người dùng xem lại các cuộc hội thoại đã thực hiện
- **Actor**: Người dùng
- **Luồng chính**:
  1. Người dùng mở giao diện chat
  2. Hệ thống hiển thị các tin nhắn đã có trong session hiện tại
  3. Người dùng cuộn để xem các tin nhắn cũ
- **Kết quả**: Lịch sử chat được hiển thị

#### UC-04: Xóa lịch sử chat (Clear Chat History)
- **Mô tả**: Người dùng xóa toàn bộ lịch sử chat trong session hiện tại
- **Actor**: Người dùng
- **Luồng chính**:
  1. Người dùng nhấn nút "Clear Chat"
  2. Hệ thống xác nhận hành động
  3. Xóa toàn bộ tin nhắn trong session
  4. Hiển thị giao diện chat trống
- **Kết quả**: Lịch sử chat được xóa

#### UC-05: Tìm kiếm ngữ nghĩa (Semantic Search)
- **Mô tả**: Hệ thống thực hiện tìm kiếm ngữ nghĩa trong vector store
- **Actor**: Hệ thống (internal)
- **Luồng chính**:
  1. Embedding câu hỏi của người dùng
  2. Tìm kiếm trong vector store với hybrid search (semantic + keyword)
  3. Trả về top-k documents liên quan
- **Kết quả**: Danh sách documents liên quan được trả về

---

### Package: Chức năng Quản lý Dữ liệu

#### UC-06: Tạo/ Cập nhật Embedding (Create/Update Embedding)
- **Mô tả**: Quản trị viên tạo hoặc cập nhật embedding cho dữ liệu sản phẩm
- **Actor**: Quản trị viên
- **Điều kiện tiên quyết**: Có quyền truy cập admin, dữ liệu đã được chuẩn bị
- **Luồng chính**:
  1. Quản trị viên gọi API `/api/train`
  2. Hệ thống đọc file dữ liệu (UC-07)
  3. Xử lý và tạo embedding (include UC-07, UC-08)
  4. Lưu vector index (UC-08)
  5. Trả về kết quả thành công
- **Kết quả**: Vector index mới được tạo và lưu trữ

#### UC-07: Xử lý dữ liệu sản phẩm (Process Product Data)
- **Mô tả**: Hệ thống xử lý file markdown chứa thông tin sản phẩm
- **Actor**: Hệ thống (internal)
- **Luồng chính**:
  1. Đọc file markdown từ đường dẫn cấu hình
  2. Chia document thành các đoạn văn bản
  3. Chia nhỏ thành các nodes với SentenceSplitter
  4. Trả về danh sách nodes
- **Kết quả**: Dữ liệu được xử lý và sẵn sàng cho embedding

#### UC-08: Lưu trữ Vector (Store Vector Index)
- **Mô tả**: Hệ thống lưu trữ vector index vào storage
- **Actor**: Hệ thống (internal)
- **Luồng chính**:
  1. Tạo VectorStoreIndex từ nodes và embedding model
  2. Đặt index ID
  3. Persist index vào thư mục `data/embedding/`
  4. Lưu các file JSON (vector_store, docstore, index_store)
- **Kết quả**: Vector index được lưu trữ thành công

---

### Package: Chức năng RAG

#### UC-09: Truy xuất ngữ cảnh (Retrieve Context)
- **Mô tả**: Hệ thống truy xuất ngữ cảnh liên quan từ vector store
- **Actor**: Hệ thống (internal)
- **Luồng chính**:
  1. Embedding câu hỏi của người dùng
  2. Load vector index từ storage
  3. Tìm kiếm với hybrid retriever (semantic + keyword)
  4. Trả về top-k documents liên quan nhất
- **Kết quả**: Context liên quan được truy xuất

#### UC-10: Tạo phản hồi với LLM (Generate Response with LLM)
- **Mô tả**: Hệ thống sử dụng LLM để tạo phản hồi dựa trên context
- **Actor**: Hệ thống (internal)
- **Luồng chính**:
  1. Nhận context từ UC-09
  2. Tạo prompt template với context và câu hỏi
  3. Gọi OpenAI GPT-4o API (include UC-12)
  4. LLM tạo phản hồi
  5. Trả về response generator
- **Kết quả**: Phản hồi được tạo từ LLM

#### UC-11: Stream phản hồi (Stream Response)
- **Mô tả**: Hệ thống stream phản hồi từ LLM về client
- **Actor**: Hệ thống (internal)
- **Luồng chính**:
  1. Nhận response generator từ UC-10
  2. Stream từng chunk qua Server-Sent Events (SSE)
  3. Format data theo format SSE (`data: {json}\n\n`)
  4. Gửi về frontend
  5. Frontend hiển thị từng phần phản hồi
- **Kết quả**: Phản hồi được stream về client theo thời gian thực

---

### Package: Chức năng Hệ thống

#### UC-12: Xác thực API Key (Authenticate API Key)
- **Mô tả**: Hệ thống xác thực API key cho các dịch vụ bên ngoài
- **Actor**: Hệ thống (internal)
- **Luồng chính**:
  1. Đọc API key từ environment variables hoặc config
  2. Xác thực API key với service provider (OpenAI, Gemini)
  3. Trả về kết quả xác thực
- **Kết quả**: API key hợp lệ và sẵn sàng sử dụng

#### UC-13: Quản lý cấu hình (Manage Configuration)
- **Mô tả**: Quản trị viên quản lý các cấu hình hệ thống
- **Actor**: Quản trị viên
- **Luồng chính**:
  1. Quản trị viên truy cập file cấu hình (.env hoặc config)
  2. Cập nhật các thông số: API keys, model names, data paths
  3. Lưu cấu hình
  4. Hệ thống reload cấu hình
- **Kết quả**: Cấu hình được cập nhật

---

## Quan hệ giữa các Use Case

### Quan hệ Include (Bắt buộc)
- UC-01 includes UC-05: Gửi tin nhắn phải tìm kiếm ngữ nghĩa
- UC-01 includes UC-09: Gửi tin nhắn phải truy xuất ngữ cảnh
- UC-09 includes UC-10: Truy xuất ngữ cảnh để tạo phản hồi
- UC-10 includes UC-11: Tạo phản hồi phải stream về client
- UC-10 includes UC-12: Sử dụng LLM cần xác thực API key
- UC-06 includes UC-07: Tạo embedding phải xử lý dữ liệu
- UC-06 includes UC-08: Tạo embedding phải lưu vector
- UC-06 includes UC-12: Training cần xác thực API key

### Quan hệ Extend (Mở rộng)
- UC-02 extends UC-01: Nhận phản hồi mở rộng từ gửi tin nhắn
- UC-11 extends UC-10: Stream phản hồi mở rộng từ tạo phản hồi

### Quan hệ Uses (Sử dụng)
- UC-05 uses UC-09: Tìm kiếm ngữ nghĩa sử dụng truy xuất ngữ cảnh

---

## Luồng xử lý chính

### Luồng Chat với RAG

```
1. User → UC-01: Gửi tin nhắn
   ↓
2. UC-05: Tìm kiếm ngữ nghĩa
   ↓
3. UC-09: Truy xuất ngữ cảnh từ vector store
   ↓
4. UC-10: Tạo phản hồi với LLM (có context)
   ↓
5. UC-11: Stream phản hồi về client
   ↓
6. UC-02: Người dùng nhận phản hồi
```

### Luồng Training Embedding

```
1. Admin → UC-06: Tạo/ Cập nhật Embedding
   ↓
2. UC-07: Xử lý dữ liệu sản phẩm
   ↓
3. Tạo embedding với HuggingFace model
   ↓
4. UC-08: Lưu trữ Vector Index
   ↓
5. Thành công: Vector index đã sẵn sàng
```

---

## Biểu đồ Use Case

Để xem biểu đồ Use Case dạng hình ảnh, bạn có thể:

1. **Sử dụng PlantUML**: Mở file `USE_CASE_DIAGRAM.puml` trong editor hỗ trợ PlantUML (VS Code với extension PlantUML, hoặc online tại http://www.plantuml.com/plantuml)

2. **Chuyển đổi sang PNG/SVG**: 
   - Online: http://www.plantuml.com/plantuml
   - VS Code: Cài extension "PlantUML", nhấn Alt+D để preview
   - Command line: `plantuml USE_CASE_DIAGRAM.puml`

3. **Tích hợp vào báo cáo**: Export file PlantUML sang PNG/SVG và chèn vào báo cáo Word/Latex

---

## Ghi chú cho báo cáo

- Tài liệu này mô tả đầy đủ các use case của hệ thống
- Biểu đồ PlantUML có thể được chỉnh sửa theo yêu cầu của đồ án
- Các use case được đánh số UC-01 đến UC-13 để dễ tham chiếu
- Quan hệ giữa các use case được mô tả rõ ràng (include, extend, uses)

---

*Tài liệu phục vụ báo cáo đồ án tốt nghiệp - Hệ thống AI Chatbox với RAG*
