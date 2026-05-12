import uuid

from app.config import Settings
from app.response import ConversationResponse
from app.services.llm_service import LLMService


class ChatUseCase:
    def __init__(self, settings: Settings):
        self.settings = settings
        self.llm_service = LLMService(self.settings)

    async def process_chat(self, content: str) -> str:
        """Process a chat message and return a stream of responses."""
        try:
            response = await self.llm_service.process_llm(content=content)
           
            if response is None:
                yield f"data: \n\n"
                return

            async for chunk in response.response_gen:
                
                res = ConversationResponse(
                    id=str(uuid.uuid4()),
                    object="",
                    created=0,
                    model="",
                    system_fingerprint="",
                    content=chunk
                )
                yield f"data: {res.json()}\n\n"

        except Exception as e:
           
            yield f"data: \n\n"
