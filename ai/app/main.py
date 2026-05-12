import os

from fastapi.middleware.cors import CORSMiddleware
from app.container import Container

container = Container()
app = container.app()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include all routes
app.include_router(container.chat_router().get_router, prefix="/api/chat", tags=["chat_router"])
app.include_router(container.train_router().get_router, prefix="/api/train", tags=["train_router"])
