import re
import requests
import trafilatura
from bs4 import BeautifulSoup

from core.utils import clean_text, extract_domain


def extract_content_from_url(url: str) -> dict:
    result = {
        "url": url,
        "title": None,
        "domain": extract_domain(url),
        "author": None,
        "published_at": None,
        "extracted_text": None,
    }

    try:
        downloaded = trafilatura.fetch_url(url)
        if downloaded:
            extracted = trafilatura.extract(
                downloaded,
                include_links=False,
                include_images=False,
                with_metadata=False,
            )
            if extracted:
                result["extracted_text"] = clean_text(extracted)

        response = requests.get(
            url,
            timeout=20,
            headers={"User-Agent": "Mozilla/5.0"},
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        if not result["title"] and soup.title:
            result["title"] = clean_text(soup.title.get_text())

        author_meta = (
            soup.find("meta", attrs={"name": "author"})
            or soup.find("meta", attrs={"property": "author"})
            or soup.find("meta", attrs={"property": "article:author"})
        )
        if author_meta:
            result["author"] = clean_text(author_meta.get("content", ""))

        date_meta = (
            soup.find("meta", attrs={"property": "article:published_time"})
            or soup.find("meta", attrs={"name": "pubdate"})
            or soup.find("time")
        )
        if date_meta:
            if hasattr(date_meta, "get"):
                result["published_at"] = clean_text(
                    date_meta.get("content", "") or date_meta.get("datetime", "") or date_meta.get_text(" ", strip=True)
                )

        if not result["extracted_text"]:
            paragraphs = [p.get_text(" ", strip=True) for p in soup.find_all("p")]
            result["extracted_text"] = clean_text(" ".join(paragraphs[:30]))

    except Exception:
        pass

    return result