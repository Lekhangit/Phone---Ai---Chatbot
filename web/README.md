# AI Chatbox Web Interface

Giao diện web React tương tự ChatGPT để tương tác với AI Chatbox API.

## Cài đặt

1. Cài đặt dependencies:
```bash
cd app/web
npm install
```

## Chạy ứng dụng

### Development mode:
```bash
npm run dev
```

Ứng dụng sẽ chạy tại http://localhost:3000

### Build production:
```bash
npm run build
```

## Yêu cầu

- Node.js >= 16
- FastAPI backend phải chạy tại http://127.0.0.1:9999

## Tính năng

- Giao diện chat tương tự ChatGPT
- Streaming response từ API
- Auto-scroll khi có tin nhắn mới
- Responsive design
- Dark theme
- Hỗ trợ Enter để gửi, Shift+Enter để xuống dòng

