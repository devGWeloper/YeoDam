from datetime import datetime
from typing import List
from sqlalchemy.orm import Session

from app.models.diary import Diary
from app.models.user import User
from app.schemas.diary import DiaryCreate


class DiaryService:
    def __init__(self, db: Session):
        self.db = db

    def create_diary(self, user: User, diary_data: DiaryCreate) -> Diary:
        """Create a new diary entry."""
        diary = Diary(
            user_id=user.id,
            content=diary_data.content,
            entry_date=datetime.utcnow(),
        )
        self.db.add(diary)
        self.db.commit()
        self.db.refresh(diary)
        return diary

    def get_diary(self, diary_id: str, user_id: str) -> Diary | None:
        """Get a specific diary entry."""
        return self.db.query(Diary).filter(
            Diary.id == diary_id,
            Diary.user_id == user_id
        ).first()

    def get_diaries(
        self,
        user_id: str,
        skip: int = 0,
        limit: int = 20
    ) -> List[Diary]:
        """Get user's diary entries with pagination."""
        return self.db.query(Diary).filter(
            Diary.user_id == user_id
        ).order_by(Diary.entry_date.desc()).offset(skip).limit(limit).all()

    def get_recent_diaries(self, user_id: str, limit: int = 10) -> List[Diary]:
        """Get recent diary entries for AI context."""
        return self.db.query(Diary).filter(
            Diary.user_id == user_id
        ).order_by(Diary.entry_date.desc()).limit(limit).all()

    def update_diary_ai_response(
        self,
        diary: Diary,
        empathy: str,
        observation: str,
        advice: str | None = None
    ) -> Diary:
        """Update diary with AI response."""
        diary.ai_empathy = empathy
        diary.ai_observation = observation
        if advice:
            diary.ai_advice = advice
        self.db.commit()
        self.db.refresh(diary)
        return diary

    def update_user_choice(self, diary: Diary, choice: str) -> Diary:
        """Update user's choice for a diary entry."""
        diary.user_choice = choice
        self.db.commit()
        self.db.refresh(diary)
        return diary

    def delete_diary(self, diary: Diary) -> None:
        """Delete a diary entry."""
        self.db.delete(diary)
        self.db.commit()
