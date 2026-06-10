import os
import json
from typing import Any, cast

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()


class OpenAIClientWrapper:
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("Lipsește OPENAI_API_KEY în variabilele de mediu.")

        self.client = OpenAI(api_key=api_key)
        self.model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

    def json_response(
        self,
        system_prompt: str,
        user_prompt: str,
        schema: dict[str, Any],
        schema_name: str = "structured_output",
    ) -> dict[str, Any]:
        response = self.client.responses.create(
            model=self.model,
            instructions=system_prompt,
            input=user_prompt,
            text=cast(Any, {
                "format": {
                    "type": "json_schema",
                    "name": schema_name,
                    "schema": schema,
                    "strict": True,
                }
            }),
        )

        text_output = response.output_text
        if not text_output:
            raise ValueError("Modelul nu a returnat output text.")

        return json.loads(text_output)