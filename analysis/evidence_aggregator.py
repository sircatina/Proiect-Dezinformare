from core.enums import Stance


def aggregate_scores(sources: list) -> dict:
    support_score = sum(s.source_score for s in sources if s.stance == Stance.SUPPORT)
    refute_score = sum(s.source_score for s in sources if s.stance == Stance.REFUTE)
    mixed_score = sum(s.source_score for s in sources if s.stance == Stance.MIXED)

    strong_support_count = sum(1 for s in sources if s.stance == Stance.SUPPORT and s.source_score >= 60)
    strong_refute_count = sum(1 for s in sources if s.stance == Stance.REFUTE and s.source_score >= 60)

    usable_evidence_score = sum(
        s.source_score for s in sources if s.stance in {Stance.SUPPORT, Stance.REFUTE, Stance.MIXED}
    )

    return {
        "support_score": support_score,
        "refute_score": refute_score,
        "mixed_score": mixed_score,
        "strong_support_count": strong_support_count,
        "strong_refute_count": strong_refute_count,
        "usable_evidence_score": usable_evidence_score,
    }