from abc import abstractmethod
from fastapi import APIRouter


class BaseRoutes:
    def __init__(self):
        self.router = APIRouter()
        self._init_router()

    @property
    def get_router(self):
        return self.router

    @abstractmethod
    def _init_router(self):
        """Initialize routes. To be implemented by child classes."""
        pass
