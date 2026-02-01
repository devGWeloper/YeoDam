from sqlalchemy.orm import Session

from app.models.user import User
from app.models.memory import Memory
from app.schemas.user import UserUpdate, OnboardingRequest


class UserService:
    def __init__(self, db: Session):
        self.db = db

    def get_user(self, user_id: str) -> User | None:
        """Get user by ID."""
        return self.db.query(User).filter(User.id == user_id).first()

    def update_user(self, user: User, update_data: UserUpdate) -> User:
        """Update user information."""
        update_dict = update_data.model_dump(exclude_unset=True)

        for field, value in update_dict.items():
            setattr(user, field, value)

        self.db.commit()
        self.db.refresh(user)
        return user

    def complete_onboarding(self, user: User, onboarding: OnboardingRequest) -> User:
        """Complete user onboarding and create initial memories."""
        # Update user profile
        user.nickname = onboarding.nickname or user.nickname
        user.current_state = onboarding.current_state
        user.user_intent = onboarding.user_intent
        user.onboarding_info = onboarding.onboarding_info

        # Create initial memories from onboarding
        self._create_onboarding_memories(user, onboarding)

        self.db.commit()
        self.db.refresh(user)
        return user

    def _create_onboarding_memories(self, user: User, onboarding: OnboardingRequest):
        """Create memories from onboarding information."""
        memories = []

        # Current state memory
        state_mapping = {
            "괜찮음": "현재 괜찮은 상태라고 함",
            "그냥": "현재 그냥 그런 상태라고 함",
            "버거움": "현재 버거운 상태라고 함",
        }
        if onboarding.current_state in state_mapping:
            memories.append(Memory(
                user_id=user.id,
                content=state_mapping[onboarding.current_state],
                category="emotion",
                source="onboarding",
            ))

        # User intent memories
        intent_mapping = {
            "기록": "일기 기록을 원함",
            "위로": "위로받기를 원함",
            "공감": "공감받기를 원함",
            "조언": "조언을 원함",
        }
        for intent in onboarding.user_intent:
            if intent in intent_mapping:
                memories.append(Memory(
                    user_id=user.id,
                    content=intent_mapping[intent],
                    category="preference",
                    source="onboarding",
                ))

        # Additional onboarding info
        if onboarding.onboarding_info:
            for key, value in onboarding.onboarding_info.items():
                if value:
                    memories.append(Memory(
                        user_id=user.id,
                        content=f"{key}: {value}",
                        category="fact",
                        source="onboarding",
                    ))

        for memory in memories:
            self.db.add(memory)
