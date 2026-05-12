from llama_index.llms.openai import OpenAI

from app.config import Settings
from app.services.storage_service import StorageService


class LLMService:
    def __init__(self, settings: Settings):
        self.settings = settings
        self.storage_service = StorageService(self.settings)
        self.llm = self.get_llm(settings)

    def get_llm(self, settings: Settings):
        return OpenAI(
            api_key=settings.openai_api_key,
            model=settings.openai_model,
            temperature=0.0,
            max_tokens=2048,
        )

    async def process_llm(self, content: str, is_stream: bool = True):
        try:
            return await self.storage_service.search_embedding_with_llm(
                query_str=content,
                llm=self.llm,
                is_streaming=is_stream
            )
        except Exception as e:
            print(e)
            return None
