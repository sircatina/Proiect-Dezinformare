from core.models import SourceEvidence
from scoring.source_scorer import compute_source_score


def test_source_scorer_runs():
    source = SourceEvidence(
        url="https://example.gov/article",
        title="Official report",
        domain="example.gov",
        author="John Smith",
        published_at="2026-03-01",
        extracted_text="According to the official report, the claim is supported by public data."
    )

    sources = [source]
    result = compute_source_score(source, "politics", sources)

    assert result.source_score >= 0
    assert result.strength is not None