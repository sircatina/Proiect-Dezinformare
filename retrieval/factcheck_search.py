from retrieval.web_search import search_web


def search_factchecks(claim: str, language: str, max_results: int = 5) -> list[dict]:
    if language == "ro":
        query = f'"{claim}" verificare fapte OR fact-check OR fals OR adevărat'
    else:
        query = f'"{claim}" fact check OR false OR true OR debunked'

    return search_web(query, max_results=max_results)