from langdetect import detect, DetectorFactory

DetectorFactory.seed = 0


def detect_language(text: str) -> str:
    if not text or len(text.strip()) < 10:
        return "unknown"

    try:
        lang = detect(text)
        if lang in {"ro", "en"}:
            return lang
        return lang
    except Exception:
        return "unknown"