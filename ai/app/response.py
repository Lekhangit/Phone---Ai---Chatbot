from datetime import datetime
from typing import Optional, Any, List

from pydantic import BaseModel


class ErrorDetail(BaseModel):
    field: str
    message: str


class APIResponse(BaseModel):
    success: bool
    msg: str
    data: Optional[Any] = None
    errors: Optional[List[ErrorDetail]] = None


class ConversationResponse(BaseModel):
    id: str
    object: str
    created: datetime
    model: str
    system_fingerprint: str
    content: str