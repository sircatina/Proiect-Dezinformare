import requests
import trafilatura

from core.utils import clean_text


class URLHandler:
    def load(self, raw_input: str) -> str:
        downloaded = trafilatura.fetch_url(raw_input)
        if downloaded:
            extracted = trafilatura.extract(downloaded, include_links=False, include_images=False)
            if extracted:
                return clean_text(extracted)

        response = requests.get(
            raw_input,
            timeout=20,
            headers={
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
            },
        )
        response.raise_for_status()
        return clean_text(response.text)