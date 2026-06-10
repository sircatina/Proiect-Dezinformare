CLAIM_EXTRACTION_SYSTEM_PROMPT = """
You extract the single main factual claim from user-provided text.
Return ONLY valid JSON.
No markdown.
No explanation outside JSON.

Expected format:
{"main_claim":"..."}
"""

FACT_OPINION_SYSTEM_PROMPT = """
You classify whether a claim is fact-checkable.
Return ONLY valid JSON.
No markdown.
No explanation outside JSON.

Expected format:
{"fact_checkable": true, "explanation":"..."}
"""

STANCE_DETECTION_SYSTEM_PROMPT = """
You determine the stance of a source relative to a claim.
Allowed stance values:
support, refute, mixed, irrelevant, unknown

Return ONLY valid JSON.
No markdown.
No explanation outside JSON.

Expected format:
{"stance":"support", "explanation":"..."}
"""