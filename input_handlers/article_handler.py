from core.utils import clean_text


class ArticleHandler:
    def load(self, raw_input: str) -> str:
        return clean_text(raw_input)