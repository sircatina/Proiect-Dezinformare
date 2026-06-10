def score_source_type(domain: str, title: str | None, text: str | None) -> int:
    domain = (domain or "").lower()
    title = (title or "").lower()
    text = (text or "").lower()

    factcheck_markers = ["fact check", "fact-check", "verificare", "debunk", "claim review"]
    official_domains = [".gov", ".edu", ".int", "europa.eu", "who.int", "cdc.gov", "gov.ro"]

    if any(marker in title or marker in text for marker in factcheck_markers):
        return 40

    if any(marker in domain for marker in official_domains):
        return 35

    news_markers = ["news", "times", "journal", "post", "reuters", "bbc", "media"]
    if any(marker in domain for marker in news_markers):
        return 25

    org_markers = [".org"]
    if any(marker in domain for marker in org_markers):
        return 15

    blog_markers = ["blog", "wordpress", "substack", "medium.com"]
    if any(marker in domain for marker in blog_markers):
        return 10

    return 5