from dependency_injector import containers, providers
from fastapi import FastAPI

from app.api.chat import ChatRoutes
from app.api.train import TrainRoutes
from app.config import Settings
from app.use_cases.chat_use_case import ChatUseCase
from app.use_cases.train_use_case import TrainUseCase


class Container(containers.DeclarativeContainer):
    """Application container."""

    config = providers.Configuration()

    settings = providers.Singleton(Settings)

    app = providers.Singleton(
        FastAPI,
        title="AI Agent Copute",
        description="API for AI Agent with chat capabilities",
        version="1.0.0"
    )

    # Routes
    chat_use_case = providers.Factory(
        ChatUseCase,
        settings=settings
    )

    chat_router = providers.Factory(
        ChatRoutes,
        chat_use_case=chat_use_case,
        settings=settings
    )

    train_use_case = providers.Factory(
        TrainUseCase,
        settings=settings
    )

    train_router = providers.Factory(
        TrainRoutes,
        train_use_case=train_use_case,
        settings=settings
    )
