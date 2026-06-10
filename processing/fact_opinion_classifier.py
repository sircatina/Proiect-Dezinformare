from llm.groq_client import GroqClientWrapper as OpenAIClientWrapper
from llm.prompts import FACT_OPINION_SYSTEM_PROMPT


FACT_OPINION_SCHEMA = {
    "type": "object",
    "properties": {
        "fact_checkable": {"type": "boolean"},
        "explanation": {"type": "string"}
    },
    "required": ["fact_checkable", "explanation"],
    "additionalProperties": False
}


def classify_fact_opinion(text: str, main_claim: str) -> tuple[bool, str]:
    claim = main_claim or text
    if not claim or not claim.strip():
        return False, "Nu există suficient text pentru clasificare."

    client = OpenAIClientWrapper()
    payload = client.json_response(
        system_prompt=FACT_OPINION_SYSTEM_PROMPT,
        user_prompt=f"""Text:
{text[:8000]}

Main claim:
{claim}""",
        schema=FACT_OPINION_SCHEMA,
        schema_name="fact_opinion",
    )

    fact_checkable = bool(payload.get("fact_checkable", False))
    explanation = str(payload.get("explanation", "Clasificare indisponibilă.")).strip()

    return fact_checkable, explanation