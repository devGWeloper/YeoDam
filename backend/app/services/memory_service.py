from datetime import datetime
from typing import List
from sqlalchemy.orm import Session

from app.models.memory import Memory
from app.schemas.memory import MemoryCreate, MemoryUpdate


class MemoryService:
    def __init__(self, db: Session):
        self.db = db

    def create_memory(self, user_id: str, memory_data: MemoryCreate) -> Memory:
        """Create a new memory."""
        memory = Memory(
            user_id=user_id,
            content=memory_data.content,
            category=memory_data.category,
            source=memory_data.source,
        )
        self.db.add(memory)
        self.db.commit()
        self.db.refresh(memory)
        return memory

    def get_memory(self, memory_id: str, user_id: str) -> Memory | None:
        """Get a specific memory."""
        return self.db.query(Memory).filter(
            Memory.id == memory_id,
            Memory.user_id == user_id
        ).first()

    def get_memories(
        self,
        user_id: str,
        active_only: bool = True,
        skip: int = 0,
        limit: int = 50
    ) -> List[Memory]:
        """Get user's memories with optional filtering."""
        query = self.db.query(Memory).filter(Memory.user_id == user_id)

        if active_only:
            query = query.filter(Memory.is_active == True)

        return query.order_by(Memory.last_referenced_at.desc()).offset(skip).limit(limit).all()

    def get_active_memories(self, user_id: str) -> List[Memory]:
        """Get all active memories for AI context."""
        return self.db.query(Memory).filter(
            Memory.user_id == user_id,
            Memory.is_active == True
        ).order_by(Memory.last_referenced_at.desc()).all()

    def update_memory(self, memory: Memory, update_data: MemoryUpdate) -> Memory:
        """Update a memory."""
        update_dict = update_data.model_dump(exclude_unset=True)

        for field, value in update_dict.items():
            setattr(memory, field, value)

        self.db.commit()
        self.db.refresh(memory)
        return memory

    def toggle_memory(self, memory: Memory) -> Memory:
        """Toggle memory active status."""
        memory.is_active = not memory.is_active
        self.db.commit()
        self.db.refresh(memory)
        return memory

    def delete_memory(self, memory: Memory) -> None:
        """Delete a memory."""
        self.db.delete(memory)
        self.db.commit()

    def update_last_referenced(self, memory_ids: List[str]) -> None:
        """Update last_referenced_at for memories that were used."""
        self.db.query(Memory).filter(Memory.id.in_(memory_ids)).update(
            {"last_referenced_at": datetime.utcnow()},
            synchronize_session=False
        )
        self.db.commit()

    def extract_and_save_memory(
        self,
        user_id: str,
        content: str,
        category: str,
        source: str = "diary"
    ) -> Memory:
        """Extract and save a new memory from content."""
        # Check for duplicate
        existing = self.db.query(Memory).filter(
            Memory.user_id == user_id,
            Memory.content == content,
            Memory.is_active == True
        ).first()

        if existing:
            existing.last_referenced_at = datetime.utcnow()
            self.db.commit()
            return existing

        memory = Memory(
            user_id=user_id,
            content=content,
            category=category,
            source=source,
        )
        self.db.add(memory)
        self.db.commit()
        self.db.refresh(memory)
        return memory
