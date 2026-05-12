from app.api.base_route import BaseRoutes
from app.config import Settings
from app.use_cases.train_use_case import TrainUseCase


class TrainRoutes(BaseRoutes):
    def __init__(self, train_use_case: TrainUseCase, settings: Settings):
        super().__init__()
        self._train_use_case = train_use_case
        self.settings = settings

    def _init_router(self):
        self.router.add_api_route(
            methods=["POST"],
            path="",
            endpoint=self._upload,
        )

    async def _upload(self):
        return await self._train_use_case.process_embedding()
