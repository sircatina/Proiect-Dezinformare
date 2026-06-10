import re
from urllib.parse import urlparse


def clean_text(text: str) -> str:
    if not text:
        return ""
    text = re.sub(r"\s+", " ", text).strip()
    return text


def truncate_text(text: str, max_chars: int) -> str:
    if not text:
        return ""
    if len(text) <= max_chars:
        return text
    return text[:max_chars].rsplit(" ", 1)[0]


def extract_domain(url: str) -> str:
    try:
        return urlparse(url).netloc.lower()
    except Exception:
        return ""


def is_probably_url(text: str) -> bool:
    return text.startswith("http://") or text.startswith("https://")


def safe_int(value, default=0) -> int:
    try:
        return int(value)
    except Exception:
        return default