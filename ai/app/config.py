from typing import Optional

from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8', extra="ignore")
    app_name: str = "AI Agent Copute"
    gemini_api_key: Optional[str] = None
    gemini_base_url: Optional[str] = None
    gemini_model: Optional[str] = "gemini-2.0-flash"
    openai_api_key: Optional[str] = None
    openai_model: Optional[str] = "gpt-4o"
    embedding_model: Optional[str] = "BAAI/bge-m3"
    data_path: Optional[str] = "app/data"
    data_file_name: Optional[str] = "products.md"