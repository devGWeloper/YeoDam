import json
import re
from typing import Any


class ResponseParser:
    @staticmethod
    def parse_json_response(response: str) -> dict[str, Any]:
        """Parse JSON from AI response, handling potential formatting issues."""
        # Try to extract JSON from the response
        try:
            # First, try direct parsing
            return json.loads(response)
        except json.JSONDecodeError:
            pass

        # Try to find JSON in the response
        json_match = re.search(r'\{[\s\S]*\}', response)
        if json_match:
            try:
                return json.loads(json_match.group())
            except json.JSONDecodeError:
                pass

        # Return empty dict if parsing fails
        return {}

    @staticmethod
    def parse_diary_response(response: str) -> dict[str, str]:
        """Parse diary response from AI."""
        parsed = ResponseParser.parse_json_response(response)

        return {
            "empathy": parsed.get("empathy", "오늘 하루 수고했어요."),
            "observation": parsed.get("observation", ""),
            "advice": parsed.get("advice"),
        }

    @staticmethod
    def parse_continue_response(response: str) -> str:
        """Parse continue conversation response from AI."""
        parsed = ResponseParser.parse_json_response(response)
        return parsed.get("message", "더 이야기해 주세요.")

    @staticmethod
    def parse_memory_extraction(response: str) -> list[dict[str, str]]:
        """Parse memory extraction response from AI."""
        parsed = ResponseParser.parse_json_response(response)
        memories = parsed.get("memories", [])

        valid_categories = {"preference", "fact", "emotion", "stressor"}
        valid_memories = []

        for memory in memories:
            if isinstance(memory, dict) and "content" in memory:
                category = memory.get("category", "fact")
                if category not in valid_categories:
                    category = "fact"
                valid_memories.append({
                    "content": memory["content"],
                    "category": category
                })

        return valid_memories
