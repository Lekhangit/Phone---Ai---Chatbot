from starlette.responses import JSONResponse
from app.response import APIResponse
from app.services.storage_service import StorageService


class TrainUseCase:
    def __init__(self, settings):
        self.settings = settings

    async def process_embedding(self):
        """Processing for update data."""
        try:
            storage_service = StorageService(self.settings)
            content = await storage_service.create_embedding(self.settings.data_file_name)

            return JSONResponse(
                content=APIResponse(
                    data=content,
                    msg="OK",
                    success=True
                ).dict(),
                status_code=200
            )

        except Exception as e:
            raise ValueError(f"{e}")
