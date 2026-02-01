from datetime import datetime
from pydantic import BaseModel


class MemoryCreate(BaseModel):
    content: str
    category: str | None = None  # "preference" | "fact" | "emotion" | "stressor"
    source: str | None = None    # "onboarding" | "diary" | "conversation"


class MemoryUpdate(BaseModel):
    content: str | None = None
    category: str | None = None
    is_active: bool | None = None


class MemoryResponse(BaseModel):
    id: str
    user_id: str
    content: str
    category: str | None
    source: str | None
    is_active: bool
    last_referenced_at: datetime
    created_at: datetime
    updated_at: datetime | None

    class Config:
        from_attributes = True
