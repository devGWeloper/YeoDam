from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.diary_service import DiaryService
from app.services.ai_service import AIService
from app.core.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/api/ai", tags=["ai"])


class DiaryIdRequest(BaseModel):
    diary_id: str


class AdviceResponse(BaseModel):
    advice: str


class ContinueResponse(BaseModel):
    message: str


@router.post("/advice", response_model=AdviceResponse)
async def get_advice(
    request: DiaryIdRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get AI advice for a specific diary entry."""
    diary_service = DiaryService(db)
    ai_service = AIService(db)

    diary = diary_service.get_diary(request.diary_id, current_user.id)

    if not diary:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Diary not found"
        )

    # Update user choice
    diary_service.update_user_choice(diary, "advice")

    # Generate advice
    advice = await ai_service.generate_advice(current_user, diary)

    return AdviceResponse(advice=advice)


@router.post("/continue", response_model=ContinueResponse)
async def continue_conversation(
    request: DiaryIdRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Continue conversation about a diary entry."""
    diary_service = DiaryService(db)
    ai_service = AIService(db)

    diary = diary_service.get_diary(request.diary_id, current_user.id)

    if not diary:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Diary not found"
        )

    # Update user choice
    diary_service.update_user_choice(diary, "continue")

    # Generate follow-up question
    message = await ai_service.generate_continue_response(current_user, diary)

    return ContinueResponse(message=message)
