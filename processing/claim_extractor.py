from llm.groq_client import GroqClientWrapper as OpenAIClientWrapper
from llm.prompts import CLAIM_EXTRACTION_SYSTEM_PROMPT


CLAIM_SCHEMA = {
    "type": "object",
    "properties": {
        "main_claim": {"type": "string"}
    },
    "required": ["main_claim"],
    "additionalProperties": False
}


def extract_main_claim(text: str) -> str:
    if not text or not text.strip():
        return ""

    client = OpenAIClientWrapper()
    payload = client.json_response(
        system_prompt=CLAIM_EXTRACTION_SYSTEM_PROMPT,
        user_prompt=f"""Text:
{text[:12000]}""",
        schema=CLAIM_SCHEMA,
        schema_name="claim_extraction",
    )

    claim = payload.get("main_claim", "")
    return claim.strip() if isinstance(claim, str) else ""