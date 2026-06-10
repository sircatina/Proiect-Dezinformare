from core.enums import Verdict


def determine_verdict(
    is_fact_checkable: bool,
    support_score: int,
    refute_score: int,
    mixed_score: int,
    strong_support_count: int,
    strong_refute_count: int,
    usable_evidence_score: int,
) -> Verdict:
    if not is_fact_checkable:
        return Verdict.OPINION_NOT_FACT_CHECKABLE

    if (
        support_score >= 80
        and support_score >= refute_score * 2
        and strong_support_count >= 1
    ):
        return Verdict.TRUE_SUPPORTED

    if (
        refute_score >= 80
        and refute_score >= support_score * 2
        and strong_refute_count >= 1
    ):
        return Verdict.FALSE_REFUTED

    if (
        (support_score >= 40 and refute_score >= 40)
        or mixed_score >= 50
    ):
        return Verdict.MIXED_MISLEADING

    if usable_evidence_score < 50:
        return Verdict.NOT_ENOUGH_EVIDENCE

    return Verdict.NOT_ENOUGH_EVIDENCE


def compute_confidence(verdict, usable_evidence_score: int) -> str:
    if verdict in {Verdict.TRUE_SUPPORTED, Verdict.FALSE_REFUTED} and usable_evidence_score >= 100:
        return "High"
    if usable_evidence_score >= 60:
        return "Medium"
    return "Low"