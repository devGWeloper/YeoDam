from datetime import datetime
from typing import List, Any
from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    email: EmailStr
    password: str
    nickname: str | None = None


class UserUpdate(BaseModel):
    nickname: str | None = None
    current_state: str | None = None  # "괜찮음" | "그냥" | "버거움"
    user_intent: List[str] | None = None
    advice_enabled: bool | None = None


class OnboardingRequest(BaseModel):
    nickname: str | None = None
    current_state: str  # "괜찮음" | "그냥" | "버거움"
    user_intent: List[str]  # ["기록", "위로", "공감", "조언"]
    onboarding_info: dict[str, Any] | None = None  # 나이, 직업, 관심사 등


class UserResponse(BaseModel):
    id: str
    email: str
    nickname: str | None
    current_state: str | None
    user_intent: List[str]
    advice_enabled: bool
    created_at: datetime
    updated_at: datetime | None

    class Config:
        from_attributes = True
