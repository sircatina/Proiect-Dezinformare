import requests
from bs4 import BeautifulSoup


def search_web(query: str, max_results: int = 10) -> list[dict]:
    url = "https://html.duckduckgo.com/html/"
    response = requests.post(
        url,
        data={"q": query},
        timeout=20,
        headers={
            "User-Agent": "Mozilla/5.0"
        },
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    results = []

    for result in soup.select(".result"):
        a_tag = result.select_one(".result__title a")
        snippet_tag = result.select_one(".result__snippet")

        if not a_tag:
            continue

        href = a_tag.get("href", "")
        title = a_tag.get_text(" ", strip=True)
        snippet = snippet_tag.get_text(" ", strip=True) if snippet_tag else ""

        results.append({
            "title": title,
            "url": href,
            "snippet": snippet,
        })

        if len(results) >= max_results:
            break

    return results