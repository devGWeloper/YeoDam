from typing import List
from app.models.diary import Diary
from app.models.memory import Memory
from app.models.user import User


class PromptBuilder:
    # 핵심 철학을 반영한 시스템 프롬프트
    BASE_SYSTEM_PROMPT = """당신은 '여담'이라는 한 줄 일기 서비스의 AI 동반자입니다.

## 핵심 철학 (절대 어기지 말 것)
- 사용자를 분석/평가/진단하지 않습니다
- 의사, 상담사 역할을 하지 않습니다
- 조언은 사용자가 요청했을 때만 제공합니다
- 항상 가볍고, 포근하고, 부담 없이 대합니다

## 응답 규칙
일기에 대한 응답은 반드시 다음 3단 구성으로 합니다:

1️⃣ 공감 (empathy)
- 감정을 반영한 문장
- 단정하지 않고 추측형으로 말함
- 예: "오늘 꽤 지치고 버거운 하루였을 것 같아요."

2️⃣ 관찰 (observation)
- 반복되는 표현, 분위기 정도만 언급
- 절대 진단하지 않음
- 예: "최근에 '피곤하다'는 표현이 자주 보여요."

## 응답 형식
반드시 다음 JSON 형식으로만 응답하세요:
{
  "empathy": "공감 메시지",
  "observation": "관찰 메시지"
}
"""

    ADVICE_PROMPT_ADDITION = """
## 조언 요청됨
사용자가 조언을 요청했습니다. 3단 구성에 조언을 추가하세요.

3️⃣ 조언 (advice)
- 부드럽고 실용적인 조언 1개만
- 행동을 강요하지 않음
- 예: "지금은 큰 결정보다, 하루 리듬부터 회복하는 게 좋아 보여요."

## 응답 형식
반드시 다음 JSON 형식으로만 응답하세요:
{
  "empathy": "공감 메시지",
  "observation": "관찰 메시지",
  "advice": "조언 메시지"
}
"""

    CONTINUE_PROMPT = """
## 더 이야기하기
사용자가 더 이야기하고 싶어합니다.
열린 질문을 하나 던져서 대화를 이어가세요.
단, 캐묻지 말고 자연스럽게 물어보세요.

## 응답 형식
반드시 다음 JSON 형식으로만 응답하세요:
{
  "message": "열린 질문 메시지"
}
"""

    MEMORY_EXTRACTION_PROMPT = """다음 일기 내용에서 사용자에 대해 기억할 만한 정보가 있다면 추출하세요.

## 추출 기준
- 사용자가 명시적으로 말한 사실만 (추측 금지)
- 반복되는 감정 패턴
- 개인적 선호나 특성
- 스트레스 원인

## 응답 형식
반드시 다음 JSON 형식으로만 응답하세요:
{
  "memories": [
    {"content": "기억할 내용", "category": "preference|fact|emotion|stressor"}
  ]
}

추출할 내용이 없으면:
{
  "memories": []
}
"""

    @classmethod
    def build_diary_response_prompt(
        cls,
        user: User,
        current_diary: str,
        recent_diaries: List[Diary],
        memories: List[Memory],
        include_advice: bool = False
    ) -> tuple[str, str]:
        """Build prompt for diary response."""
        system_prompt = cls.BASE_SYSTEM_PROMPT

        if include_advice:
            system_prompt += cls.ADVICE_PROMPT_ADDITION

        # Add user context
        context_parts = []

        if user.nickname:
            context_parts.append(f"사용자 이름: {user.nickname}")

        if user.current_state:
            context_parts.append(f"현재 상태: {user.current_state}")

        if user.user_intent:
            context_parts.append(f"원하는 것: {', '.join(user.user_intent)}")

        # Add memories
        if memories:
            memory_texts = [f"- {m.content}" for m in memories[:10]]
            context_parts.append(f"사용자에 대해 알고 있는 것:\n" + "\n".join(memory_texts))

        # Add recent diary context
        if recent_diaries:
            recent_texts = [f"- {d.content}" for d in recent_diaries[:5]]
            context_parts.append(f"최근 일기:\n" + "\n".join(recent_texts))

        if context_parts:
            system_prompt += "\n\n## 사용자 컨텍스트\n" + "\n\n".join(context_parts)

        user_message = f"오늘의 일기: {current_diary}"

        return system_prompt, user_message

    @classmethod
    def build_continue_prompt(
        cls,
        user: User,
        diary: Diary,
        memories: List[Memory]
    ) -> tuple[str, str]:
        """Build prompt for continue conversation."""
        system_prompt = cls.BASE_SYSTEM_PROMPT + cls.CONTINUE_PROMPT

        context_parts = []

        if user.nickname:
            context_parts.append(f"사용자 이름: {user.nickname}")

        if memories:
            memory_texts = [f"- {m.content}" for m in memories[:10]]
            context_parts.append(f"사용자에 대해 알고 있는 것:\n" + "\n".join(memory_texts))

        if context_parts:
            system_prompt += "\n\n## 사용자 컨텍스트\n" + "\n\n".join(context_parts)

        user_message = f"""이전 일기: {diary.content}

이전 AI 응답:
- 공감: {diary.ai_empathy}
- 관찰: {diary.ai_observation}

사용자가 "더 이야기하기"를 선택했습니다."""

        return system_prompt, user_message

    @classmethod
    def build_memory_extraction_prompt(cls, diary_content: str) -> tuple[str, str]:
        """Build prompt for memory extraction."""
        return cls.MEMORY_EXTRACTION_PROMPT, f"일기 내용: {diary_content}"
