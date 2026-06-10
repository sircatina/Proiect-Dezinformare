from core.enums import Stance
from llm.groq_client import GroqClientWrapper as OpenAIClientWrapper
from llm.prompts import STANCE_DETECTION_SYSTEM_PROMPT


STANCE_SCHEMA = {
    "type": "object",
    "properties": {
        "stance": {
            "type": "string",
            "enum": ["support", "refute", "mixed", "irrelevant", "unknown"]
        },
        "explanation": {"type": "string"}
    },
    "required": ["stance", "explanation"],
    "additionalProperties": False
}


def detect_stance(claim: str, source_text: str) -> tuple[Stance, str]:
    if not source_text or not source_text.strip():
        return Stance.UNKNOWN, "Nu a putut fi extras suficient text din sursă."

    client = OpenAIClientWrapper()
    payload = client.json_response(
        system_prompt=STANCE_DETECTION_SYSTEM_PROMPT,
        user_prompt=f"""Claim:
{claim}

Source text:
{source_text[:10000]}""",
        schema=STANCE_SCHEMA,
        schema_name="stance_detection",
    )

    stance_raw = str(payload.get("stance", "unknown")).strip().lower()
    explanation = str(payload.get("explanation", "Poziția sursei nu a putut fi stabilită clar.")).strip()

    try:
        stance = Stance(stance_raw)
    except Exception:
        stance = Stance.UNKNOWN

    return stance, explanation