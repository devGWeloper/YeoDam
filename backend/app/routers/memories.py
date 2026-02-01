from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.memory import MemoryResponse, MemoryUpdate
from app.services.memory_service import MemoryService
from app.core.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/api/memories", tags=["memories"])


@router.get("", response_model=List[MemoryResponse])
def get_memories(
    active_only: bool = True,
    skip: int = 0,
    limit: int = 50,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user's memories."""
    memory_service = MemoryService(db)
    return memory_service.get_memories(
        current_user.id,
        active_only=active_only,
        skip=skip,
        limit=limit
    )


@router.get("/{memory_id}", response_model=MemoryResponse)
def get_memory(
    memory_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific memory."""
    memory_service = MemoryService(db)
    memory = memory_service.get_memory(memory_id, current_user.id)

    if not memory:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Memory not found"
        )

    return memory


@router.patch("/{memory_id}", response_model=MemoryResponse)
def update_memory(
    memory_id: str,
    update_data: MemoryUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update a memory."""
    memory_service = MemoryService(db)
    memory = memory_service.get_memory(memory_id, current_user.id)

    if not memory:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Memory not found"
        )

    return memory_service.update_memory(memory, update_data)


@router.delete("/{memory_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_memory(
    memory_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a memory (forget it)."""
    memory_service = MemoryService(db)
    memory = memory_service.get_memory(memory_id, current_user.id)

    if not memory:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Memory not found"
        )

    memory_service.delete_memory(memory)


@router.patch("/{memory_id}/toggle", response_model=MemoryResponse)
def toggle_memory(
    memory_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Toggle memory active/inactive status."""
    memory_service = MemoryService(db)
    memory = memory_service.get_memory(memory_id, current_user.id)

    if not memory:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Memory not found"
        )

    return memory_service.toggle_memory(memory)
