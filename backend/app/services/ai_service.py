from typing import List
from sqlalchemy.orm import Session

from app.models.user import User
from app.models.diary import Diary
from app.models.memory import Memory
from app.ai.groq_client import groq_client
from app.ai.prompt_builder import PromptBuilder
from app.ai.response_parser import ResponseParser
from app.services.memory_service import MemoryService
from app.services.diary_service import DiaryService


class AIService:
    def __init__(self, db: Session):
        self.db = db
        self.memory_service = MemoryService(db)
        self.diary_service = DiaryService(db)

    async def generate_diary_response(
        self,
        user: User,
        diary: Diary,
        include_advice: bool = False
    ) -> dict[str, str]:
        """Generate AI response for a diary entry."""
        # Get context
        recent_diaries = self.diary_service.get_recent_diaries(user.id, limit=5)
        memories = self.memory_service.get_active_memories(user.id)

        # Build prompt
        system_prompt, user_message = PromptBuilder.build_diary_response_prompt(
            user=user,
            current_diary=diary.content,
            recent_diaries=[d for d in recent_diaries if d.id != diary.id],
            memories=memories,
            include_advice=include_advice
        )

        # Generate response
        raw_response = await groq_client.generate_response(
            system_prompt=system_prompt,
            user_message=user_message,
            temperature=0.7
        )

        # Parse response
        parsed = ResponseParser.parse_diary_response(raw_response)

        # Update diary with AI response
        self.diary_service.update_diary_ai_response(
            diary=diary,
            empathy=parsed["empathy"],
            observation=parsed["observation"],
            advice=parsed.get("advice")
        )

        # Extract and save memories (async, non-blocking conceptually)
        await self._extract_and_save_memories(user.id, diary.content)

        return parsed

    async def generate_advice(self, user: User, diary: Diary) -> str:
        """Generate advice for a specific diary entry."""
        memories = self.memory_service.get_active_memories(user.id)
        recent_diaries = self.diary_service.get_recent_diaries(user.id, limit=5)

        system_prompt, user_message = PromptBuilder.build_diary_response_prompt(
            user=user,
            current_diary=diary.content,
            recent_diaries=[d for d in recent_diaries if d.id != diary.id],
            memories=memories,
            include_advice=True
        )

        raw_response = await groq_client.generate_response(
            system_prompt=system_prompt,
            user_message=user_message,
            temperature=0.7
        )

        parsed = ResponseParser.parse_diary_response(raw_response)
        advice = parsed.get("advice", "지금 이 순간, 자신을 위한 작은 것 하나를 해보는 건 어떨까요?")

        # Update diary with advice
        diary.ai_advice = advice
        self.db.commit()

        return advice

    async def generate_continue_response(self, user: User, diary: Diary) -> str:
        """Generate a follow-up question for continuing the conversation."""
        memories = self.memory_service.get_active_memories(user.id)

        system_prompt, user_message = PromptBuilder.build_continue_prompt(
            user=user,
            diary=diary,
            memories=memories
        )

        raw_response = await groq_client.generate_response(
            system_prompt=system_prompt,
            user_message=user_message,
            temperature=0.8
        )

        return ResponseParser.parse_continue_response(raw_response)

    async def _extract_and_save_memories(self, user_id: str, diary_content: str) -> None:
        """Extract memories from diary content and save them."""
        system_prompt, user_message = PromptBuilder.build_memory_extraction_prompt(diary_content)

        raw_response = await groq_client.generate_response(
            system_prompt=system_prompt,
            user_message=user_message,
            temperature=0.3  # Lower temperature for more consistent extraction
        )

        memories = ResponseParser.parse_memory_extraction(raw_response)

        for memory_data in memories:
            self.memory_service.extract_and_save_memory(
                user_id=user_id,
                content=memory_data["content"],
                category=memory_data["category"],
                source="diary"
            )
