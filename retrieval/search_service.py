from retrieval.factcheck_search import search_factchecks
from retrieval.web_search import search_web
from retrieval.deduplicator import deduplicate_results, deduplicate_by_domain


def gather_search_results(claim: str, language: str, max_results: int = 10) -> list[dict]:
    factcheck_results = search_factchecks(claim, language, max_results=4)
    web_results = search_web(claim, max_results=max_results)

    merged = factcheck_results + web_results
    merged = deduplicate_results(merged)
    merged = deduplicate_by_domain(merged, max_per_domain=2)

    return merged[:max_results]