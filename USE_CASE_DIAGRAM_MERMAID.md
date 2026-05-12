# Biểu đồ Use Case - Hệ thống AI Chatbox với RAG (Mermaid)

## Biểu đồ Use Case

```mermaid
graph TB
    subgraph Actors
        User["👤 Người dùng<br/>(User)"]
        Admin["👨‍💼 Quản trị viên<br/>(Administrator)"]
    end

    subgraph Chat["💬 Chức năng Chat"]
        UC01["UC-01: Gửi tin nhắn<br/>(Send Message)"]
        UC02["UC-02: Nhận phản hồi từ AI<br/>(Receive AI Response)"]
        UC03["UC-03: Xem lịch sử chat<br/>(View Chat History)"]
        UC04["UC-04: Xóa lịch sử chat<br/>(Clear Chat History)"]
        UC05["UC-05: Tìm kiếm ngữ nghĩa<br/>(Semantic Search)"]
    end

    subgraph DataManagement["📊 Chức năng Quản lý Dữ liệu"]
        UC06["UC-06: Tạo/ Cập nhật Embedding<br/>(Create/Update Embedding)"]
        UC07["UC-07: Xử lý dữ liệu sản phẩm<br/>(Process Product Data)"]
        UC08["UC-08: Lưu trữ Vector<br/>(Store Vector Index)"]
    end

    subgraph RAG["🤖 Chức năng RAG"]
        UC09["UC-09: Truy xuất ngữ cảnh<br/>(Retrieve Context)"]
        UC10["UC-10: Tạo phản hồi với LLM<br/>(Generate Response with LLM)"]
        UC11["UC-11: Stream phản hồi<br/>(Stream Response)"]
    end

    subgraph System["⚙️ Chức năng Hệ thống"]
        UC12["UC-12: Xác thực API Key<br/>(Authenticate API Key)"]
        UC13["UC-13: Quản lý cấu hình<br/>(Manage Configuration)"]
    end

    %% User relationships
    User -->|uses| UC01
    User -->|uses| UC02
    User -->|uses| UC03
    User -->|uses| UC04
    
    %% Admin relationships
    Admin -->|uses| UC06
    Admin -->|uses| UC13

    %% Include relationships (required)
    UC01 -.->|include| UC05
    UC01 -.->|include| UC09
    UC09 -.->|include| UC10
    UC10 -.->|include| UC11
    UC10 -.->|include| UC12
    UC06 -.->|include| UC07
    UC06 -.->|include| UC08
    UC06 -.->|include| UC12

    %% Extend relationships
    UC02 -.->|extend| UC01
    UC11 -.->|extend| UC10

    %% Uses relationships
    UC05 -.->|uses| UC09

    style User fill:#e1f5ff
    style Admin fill:#fff4e1
    style UC01 fill:#d4edda
    style UC02 fill:#d4edda
    style UC03 fill:#d4edda
    style UC04 fill:#d4edda
    style UC05 fill:#d4edda
    style UC06 fill:#f8d7da
    style UC07 fill:#f8d7da
    style UC08 fill:#f8d7da
    style UC09 fill:#d1ecf1
    style UC10 fill:#d1ecf1
    style UC11 fill:#d1ecf1
    style UC12 fill:#e2e3e5
    style UC13 fill:#e2e3e5
```

## Giải thích ký hiệu

- **→** (mũi tên liền): Quan hệ sử dụng giữa Actor và Use Case
- **-.->** (mũi tên nét đứt): 
  - **include**: Quan hệ bắt buộc (include)
  - **extend**: Quan hệ mở rộng (extend)
  - **uses**: Quan hệ sử dụng (uses)

## Màu sắc

- 🔵 Xanh nhạt: Actor (Người dùng)
- 🟠 Vàng nhạt: Actor (Quản trị viên)
- 🟢 Xanh lá: Chức năng Chat
- 🔴 Đỏ nhạt: Chức năng Quản lý Dữ liệu
- 🔵 Xanh dương nhạt: Chức năng RAG
- ⚪ Xám: Chức năng Hệ thống

---

## Cách sử dụng

### 1. Trong Markdown
- File này đã chứa diagram Mermaid, có thể preview trực tiếp trong VS Code (cài extension "Markdown Preview Mermaid Support")
- Hoặc sử dụng trong GitHub/GitLab (hỗ trợ native Mermaid)

### 2. Trong báo cáo Word
- Export diagram từ VS Code hoặc online editor: https://mermaid.live/
- Lưu thành PNG/SVG và chèn vào Word

### 3. Trong Latex
- Sử dụng package `mermaid` hoặc export thành image

---

*Diagram này tương đương với file USE_CASE_DIAGRAM.puml nhưng sử dụng cú pháp Mermaid*
