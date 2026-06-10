from core.enums import SourceStrength
from scoring.source_type import score_source_type
from scoring.methodology import score_methodology
from scoring.independence import score_independence
from scoring.recency import score_recency
from scoring.author_transparency import score_author_transparency


def compute_source_score(source, topic: str, all_sources: list):
    source.source_type_score = score_source_type(source.domain, source.title, source.extracted_text)
    source.methodology_score = score_methodology(source.extracted_text, source.title)
    source.independence_score = score_independence(source, all_sources)
    source.recency_score = score_recency(source.published_at, topic)
    source.author_transparency_score = score_author_transparency(source.author)

    source.source_score = (
        source.source_type_score
        + source.methodology_score
        + source.independence_score
        + source.recency_score
        + source.author_transparency_score
    )

    if source.source_score >= 60:
        source.strength = SourceStrength.STRONG
    elif source.source_score >= 40:
        source.strength = SourceStrength.MEDIUM
    else:
        source.strength = SourceStrength.WEAK

    return source