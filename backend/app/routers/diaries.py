from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.diary import DiaryCreate, DiaryResponse, DiaryChoiceUpdate, DiaryWithAIResponse, AIResponse
from app.services.diary_service import DiaryService
from app.services.ai_service import AIService
from app.core.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/api/diaries", tags=["diaries"])


@router.post("", response_model=DiaryWithAIResponse)
async def create_diary(
    diary_data: DiaryCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new diary entry and get AI response."""
    diary_service = DiaryService(db)
    ai_service = AIService(db)

    # Create diary
    diary = diary_service.create_diary(current_user, diary_data)

    # Generate AI response
    ai_response = await ai_service.generate_diary_response(
        user=current_user,
        diary=diary,
        include_advice=False
    )

    return DiaryWithAIResponse(
        diary=DiaryResponse.model_validate(diary),
        ai_response=AIResponse(
            empathy=ai_response["empathy"],
            observation=ai_response["observation"],
            choices=["더 이야기하기", "그냥 넘기기", "조언 듣기"]
        )
    )


@router.get("", response_model=List[DiaryResponse])
def get_diaries(
    skip: int = 0,
    limit: int = 20,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user's diary entries with pagination."""
    diary_service = DiaryService(db)
    return diary_service.get_diaries(current_user.id, skip=skip, limit=limit)


@router.get("/{diary_id}", response_model=DiaryResponse)
def get_diary(
    diary_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific diary entry."""
    diary_service = DiaryService(db)
    diary = diary_service.get_diary(diary_id, current_user.id)

    if not diary:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Diary not found"
        )

    return diary


@router.delete("/{diary_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_diary(
    diary_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a diary entry."""
    diary_service = DiaryService(db)
    diary = diary_service.get_diary(diary_id, current_user.id)

    if not diary:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Diary not found"
        )

    diary_service.delete_diary(diary)


@router.patch("/{diary_id}/choice", response_model=DiaryResponse)
def update_diary_choice(
    diary_id: str,
    choice_data: DiaryChoiceUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update user's choice for a diary entry."""
    if choice_data.choice not in ["continue", "advice", "skip"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid choice. Must be 'continue', 'advice', or 'skip'"
        )

    diary_service = DiaryService(db)
    diary = diary_service.get_diary(diary_id, current_user.id)

    if not diary:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Diary not found"
        )

    return diary_service.update_user_choice(diary, choice_data.choice)
