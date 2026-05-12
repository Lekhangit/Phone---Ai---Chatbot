# AI Chatbox Backend

Backend API cho ứng dụng chat AI với RAG (Retrieval-Augmented Generation).

## Tính năng

- ✅ Chat API với streaming response
- ✅ RAG - Tìm kiếm và trả lời dựa trên dữ liệu sản phẩm
- ✅ Train/Embedding API để xử lý dữ liệu
- ✅ Hỗ trợ OpenAI và Gemini models
- ✅ CORS middleware cho frontend

## Cài đặt nhanh

```bash
# Tạo virtual environment
python -m venv venv

# Kích hoạt (Windows PowerShell)
venv\Scripts\activate

# Cài đặt dependencies
uv pip install -r pyproject.toml

# Chạy server
python run.py
```

Backend sẽ chạy tại: http://127.0.0.1:9999

## Tài liệu

Xem file `SETUP_GUIDE.md` để biết hướng dẫn chi tiết.

## API Endpoints

- `POST /api/chat` - Chat với AI (streaming response)
- `POST /api/train` - Train/embedding dữ liệu

Xem chi tiết tại: http://127.0.0.1:9999/docs

## Cấu hình

Các cấu hình có thể được đặt trong file `.env` hoặc sẽ sử dụng giá trị mặc định:

- `APP_NAME` - Tên ứng dụng (mặc định: "AI Agent Copute")
- `GEMINI_API_KEY` - API key cho Gemini
- `OPENAI_API_KEY` - API key cho OpenAI
- `EMBEDDING_MODEL` - Model embedding (mặc định: "BAAI/bge-m3")
- `DATA_PATH` - Đường dẫn đến thư mục data (mặc định: "app/data")
- `DATA_FILE_NAME` - Tên file dữ liệu (mặc định: "products.md")

