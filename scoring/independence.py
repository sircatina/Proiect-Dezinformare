from core.utils import extract_domain


def score_independence(current_source, all_sources) -> int:
    current_domain = extract_domain(current_source.url if hasattr(current_source, "url") else current_source.get("url", ""))
    same_domain_count = 0

    for source in all_sources:
        other_url = source.url if hasattr(source, "url") else source.get("url", "")
        if extract_domain(other_url) == current_domain:
            same_domain_count += 1

    if same_domain_count <= 1:
        return 20
    if same_domain_count == 2:
        return 10
    if same_domain_count == 3:
        return 5
    return 0