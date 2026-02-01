from datetime import datetime
from pydantic import BaseModel


class DiaryCreate(BaseModel):
    content: str


class DiaryUpdate(BaseModel):
    content: str | None = None


class DiaryChoiceUpdate(BaseModel):
    choice: str  # "continue" | "advice" | "skip"


class DiaryResponse(BaseModel):
    id: str
    user_id: str
    content: str
    entry_date: datetime
    ai_empathy: str | None
    ai_observation: str | None
    ai_advice: str | None
    user_choice: str | None
    created_at: datetime
    updated_at: datetime | None

    class Config:
        from_attributes = True


class DiaryWithAIResponse(BaseModel):
    diary: DiaryResponse
    ai_response: "AIResponse"


class AIResponse(BaseModel):
    empathy: str      # 1️⃣ 공감
    observation: str  # 2️⃣ 관찰
    choices: list[str] = ["더 이야기하기", "그냥 넘기기", "조언 듣기"]


DiaryWithAIResponse.model_rebuild()
