import uuid
from datetime import datetime
from sqlalchemy import Column, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


def generate_cuid() -> str:
    return str(uuid.uuid4())


class Diary(Base):
    __tablename__ = "diaries"

    id = Column(String, primary_key=True, default=generate_cuid)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    content = Column(Text, nullable=False)
    entry_date = Column(DateTime, default=datetime.utcnow)

    # AI 응답 (3단 구성)
    ai_empathy = Column(Text, nullable=True)      # 1️⃣ 공감
    ai_observation = Column(Text, nullable=True)  # 2️⃣ 관찰
    ai_advice = Column(Text, nullable=True)       # 3️⃣ 조언 (요청 시에만)

    # 사용자 선택
    user_choice = Column(String, nullable=True)  # "continue" | "advice" | "skip"

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="diaries")
