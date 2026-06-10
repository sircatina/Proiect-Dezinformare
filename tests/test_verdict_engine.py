from analysis.verdict_engine import determine_verdict
from core.enums import Verdict


def test_true_supported():
    verdict = determine_verdict(
        is_fact_checkable=True,
        support_score=100,
        refute_score=20,
        mixed_score=10,
        strong_support_count=1,
        strong_refute_count=0,
        usable_evidence_score=120,
    )
    assert verdict == Verdict.TRUE_SUPPORTED


def test_false_refuted():
    verdict = determine_verdict(
        is_fact_checkable=True,
        support_score=10,
        refute_score=100,
        mixed_score=5,
        strong_support_count=0,
        strong_refute_count=1,
        usable_evidence_score=110,
    )
    assert verdict == Verdict.FALSE_REFUTED


def test_mixed_misleading():
    verdict = determine_verdict(
        is_fact_checkable=True,
        support_score=50,
        refute_score=45,
        mixed_score=20,
        strong_support_count=0,
        strong_refute_count=0,
        usable_evidence_score=95,
    )
    assert verdict == Verdict.MIXED_MISLEADING


def test_not_enough_evidence():
    verdict = determine_verdict(
        is_fact_checkable=True,
        support_score=10,
        refute_score=15,
        mixed_score=5,
        strong_support_count=0,
        strong_refute_count=0,
        usable_evidence_score=20,
    )
    assert verdict == Verdict.NOT_ENOUGH_EVIDENCE


def test_opinion():
    verdict = determine_verdict(
        is_fact_checkable=False,
        support_score=0,
        refute_score=0,
        mixed_score=0,
        strong_support_count=0,
        strong_refute_count=0,
        usable_evidence_score=0,
    )
    assert verdict == Verdict.OPINION_NOT_FACT_CHECKABLE