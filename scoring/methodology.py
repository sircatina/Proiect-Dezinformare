import re


def score_methodology(text: str | None, title: str | None) -> int:
    content = f"{title or ''} {text or ''}".lower()

    if not content.strip():
        return 0

    score = 0

    policy_markers = ["methodology", "editorial policy", "corrections", "sources", "surse", "metodologie"]
    if any(marker in content for marker in policy_markers):
        score += 10

    links_like_markers = ["according to", "conform", "reported by", "potrivit", "raport", "study", "studiu"]
    if any(marker in content for marker in links_like_markers):
        score += 5

    if len(re.findall(r"\bhttps?://", content)) >= 1:
        score += 5

    return min(score, 20)