# Hướng dẫn cài đặt và chạy Backend API

## Vấn đề đã sửa

✅ Đã thêm giá trị mặc định cho field `app_name` trong Settings class để tránh lỗi validation.

## Cài đặt

### 1. Tạo virtual environment (nếu chưa có)

```bash
python -m venv venv
```

### 2. Kích hoạt virtual environment

**Windows (PowerShell):**
```powershell
venv\Scripts\activate
```

**Windows (CMD):**
```cmd
venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 3. Cài đặt dependencies

Sử dụng `uv` (khuyến nghị):
```bash pip install uv 
uv pip install -r pyproject.toml
```

Hoặc sử dụng `pip`:
```bash
pip install -e .
```

### 4. (Tùy chọn) Tạo file .env

Tạo file `.env` trong thư mục `ai/` nếu bạn muốn tùy chỉnh cấu hình:

```env
APP_NAME=AI Agent Copute
GEMINI_API_KEY=your_api_key
OPENAI_API_KEY=your_api_key
```

Nếu không có file `.env`, ứng dụng sẽ sử dụng giá trị mặc định từ `config.py`.

## Chạy Backend

### Cách 1: Sử dụng run.py

```bash
python run.py
```

### Cách 2: Chạy trực tiếp với uvicorn

```bash
uvicorn app.main:app --host 127.0.0.1 --port 9999 --reload
```

Backend sẽ chạy tại: **http://127.0.0.1:9999**

## Kiểm tra

Mở trình duyệt và truy cập:
- **API Documentation**: http://127.0.0.1:9999/docs
- **Alternative docs**: http://127.0.0.1:9999/redoc

## Troubleshooting

### Lỗi: "Field required [app_name]"
✅ **Đã sửa**: Field `app_name` giờ đã có giá trị mặc định.

### Lỗi: Module not found
Đảm bảo đã cài đặt đầy đủ dependencies:
```bash
uv pip install -r pyproject.toml
```

### Lỗi: Port already in use
Nếu port 9999 đang được sử dụng, thay đổi port:
```bash
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Sau đó cập nhật frontend `.env`:
```env
VITE_API_URL=http://localhost:8000
```

### Lỗi khi import modules
Đảm bảo đang chạy từ thư mục `ai/`:
```bash
cd ai
python run.py
```

## API Endpoints

- **POST /api/chat** - Chat với AI
- **POST /api/train** - Train/embedding dữ liệu

Xem chi tiết tại: http://127.0.0.1:9999/docs

