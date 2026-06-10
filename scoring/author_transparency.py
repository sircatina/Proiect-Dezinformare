def score_author_transparency(author: str | None) -> int:
    author = (author or "").strip().lower()

    if not author:
        return 0

    weak_markers = ["admin", "editorial team", "staff", "redacția", "redactia", "team"]
    if any(marker in author for marker in weak_markers):
        return 3

    if len(author.split()) >= 2:
        return 7

    return 5