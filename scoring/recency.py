from datetime import datetime, timezone


def _parse_date(date_str: str | None):
    if not date_str:
        return None

    date_str = date_str.strip()
    formats = [
        "%Y-%m-%d",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%dT%H:%M:%S%z",
        "%Y-%m-%d %H:%M:%S",
    ]

    for fmt in formats:
        try:
            return datetime.strptime(date_str[:len(fmt)], fmt)
        except Exception:
            continue

    try:
        return datetime.fromisoformat(date_str.replace("Z", "+00:00"))
    except Exception:
        return None


def score_recency(published_at: str | None, topic: str) -> int:
    dt = _parse_date(published_at)
    if not dt:
        return 0

    now = datetime.now(timezone.utc).replace(tzinfo=None)
    dt = dt.replace(tzinfo=None)

    days = (now - dt).days
    time_sensitive_topics = {"politics", "health", "current_events", "social", "economy"}

    if topic in time_sensitive_topics:
        if days <= 30:
            return 15
        if days <= 180:
            return 10
        if days <= 730:
            return 5
        return 0

    if days <= 365:
        return 15
    if days <= 1095:
        return 10
    if days <= 3650:
        return 5
    return 0