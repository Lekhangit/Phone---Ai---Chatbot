from fastapi import Request
from fastapi.responses import StreamingResponse

from app.api.base_route import BaseRoutes
from app.config import Settings
from app.use_cases.chat_use_case import ChatUseCase


class ChatRoutes(BaseRoutes):
    def __init__(self, chat_use_case: ChatUseCase, settings: Settings):
        super().__init__()
        self.settings = settings
        self._chat_use_case = chat_use_case

    def _init_router(self):
        self.router.add_api_route(
            methods=["POST"],
            path="",
            endpoint=self._chat,
        )

    async def _chat(self, request: Request):
        messages = await request.json()
        content = messages.get('content', None)

        if content is None:
            return None

        return StreamingResponse(self._chat_use_case.process_chat(content), media_type="text/event-stream")