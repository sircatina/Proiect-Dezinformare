import os
import json
from typing import Any, cast
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq


load_dotenv(dotenv_path=Path(__file__).resolve().parent.parent / ".env")


class GroqClientWrapper:
    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("Lipsește GROQ_API_KEY")

        self.client = Groq(api_key=api_key)
        self.model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

    def json_response(
        self,
        system_prompt: str,
        user_prompt: str,
        schema: dict[str, Any] | None = None,
        schema_name: str = "structured_output",
    ) -> dict[str, Any]:
        completion = self.client.chat.completions.create(
            model=self.model,
            temperature=0,
            messages=cast(Any, [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ]),
        )

        content = completion.choices[0].message.content or ""

        try:
            return json.loads(content)
        except json.JSONDecodeError:
            start = content.find("{")
            end = content.rfind("}")
            if start != -1 and end != -1 and end > start:
                candidate = content[start:end + 1]
                return json.loads(candidate)

            raise ValueError(f"Modelul Groq nu a returnat JSON valid: {content}")