from core.utils import extract_domain


def deduplicate_results(results: list[dict]) -> list[dict]:
    seen_urls = set()
    deduped = []

    for item in results:
        url = item.get("url", "").strip()
        if not url or url in seen_urls:
            continue
        seen_urls.add(url)
        deduped.append(item)

    return deduped


def deduplicate_by_domain(results: list[dict], max_per_domain: int = 2) -> list[dict]:
    counts = {}
    filtered = []

    for item in results:
        domain = extract_domain(item.get("url", ""))
        counts.setdefault(domain, 0)
        if counts[domain] >= max_per_domain:
            continue
        counts[domain] += 1
        filtered.append(item)

    return filtered