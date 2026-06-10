from input_handlers.text_handler import TextHandler
from input_handlers.article_handler import ArticleHandler
from input_handlers.url_handler import URLHandler

from processing.language_detector import detect_language
from processing.claim_extractor import extract_main_claim
from processing.fact_opinion_classifier import classify_fact_opinion
from processing.topic_classifier import classify_topic

from retrieval.search_service import gather_search_results
from retrieval.content_extractor import extract_content_from_url

from scoring.source_scorer import compute_source_score

from analysis.stance_detector import detect_stance
from analysis.evidence_aggregator import aggregate_scores
from analysis.verdict_engine import determine_verdict, compute_confidence

from output.formatter import format_result_txt
from output.txt_writer import write_txt_output

from core.models import SourceEvidence
from core.enums import InputType, Verdict


class FactCheckPipeline:
    def __init__(self, max_sources_to_analyze: int = 8):
        self.max_sources_to_analyze = max_sources_to_analyze

    def _get_handler(self, input_type: str):
        if input_type == InputType.TEXT.value:
            return TextHandler()
        if input_type == InputType.ARTICLE.value:
            return ArticleHandler()
        if input_type == InputType.URL.value:
            return URLHandler()
        raise ValueError(f"Unsupported input type: {input_type}")

    def run(self, input_type: str, raw_input: str, output_path: str = "verdict_output.txt") -> str:
        handler = self._get_handler(input_type)
        normalized_text = handler.load(raw_input)

        if not normalized_text:
            raise ValueError("Nu s-a putut obține text analizabil din input.")

        language = detect_language(normalized_text)
        main_claim = extract_main_claim(normalized_text)
        if not main_claim:
            main_claim = normalized_text[:500]

        is_fact_checkable, classification_reason = classify_fact_opinion(normalized_text, main_claim)
        topic = classify_topic(main_claim)

        if not is_fact_checkable:
            txt = format_result_txt(
                input_type=input_type,
                language=language,
                main_claim=main_claim,
                verdict=Verdict.OPINION_NOT_FACT_CHECKABLE.value,
                confidence="Low",
                short_explanation=classification_reason,
                support_score=0,
                refute_score=0,
                mixed_score=0,
                sources=[],
                limitations=[
                    "Textul nu a fost clasificat ca afirmație factuală verificabilă."
                ],
            )
            return write_txt_output(txt, output_path)

        search_results = gather_search_results(
            claim=main_claim,
            language=language,
            max_results=self.max_sources_to_analyze
        )

        sources: list[SourceEvidence] = []

        for item in search_results[:self.max_sources_to_analyze]:
            try:
                extracted = extract_content_from_url(item["url"])
                source = SourceEvidence(
                    url=extracted["url"],
                    title=extracted["title"] or item.get("title"),
                    domain=extracted["domain"],
                    author=extracted["author"],
                    published_at=extracted["published_at"],
                    extracted_text=extracted["extracted_text"],
                )
                sources.append(source)
            except Exception:
                continue

        for source in sources:
            compute_source_score(source, topic, sources)

        for source in sources:
            stance, reason = detect_stance(main_claim, source.extracted_text or "")
            source.stance = stance
            source.stance_reasoning = reason

        aggregated = aggregate_scores(sources)

        verdict = determine_verdict(
            is_fact_checkable=is_fact_checkable,
            support_score=aggregated["support_score"],
            refute_score=aggregated["refute_score"],
            mixed_score=aggregated["mixed_score"],
            strong_support_count=aggregated["strong_support_count"],
            strong_refute_count=aggregated["strong_refute_count"],
            usable_evidence_score=aggregated["usable_evidence_score"],
        )

        confidence = compute_confidence(verdict, aggregated["usable_evidence_score"])

        explanation = self._build_short_explanation(verdict, aggregated, classification_reason)

        limitations = [
            "Rezultatul depinde de sursele accesibile online la momentul analizei.",
            "Unele surse pot avea conținut incomplet sau dificil de extras automat.",
            "Poziția surselor este estimată pe baza textului extras."
        ]

        txt = format_result_txt(
            input_type=input_type,
            language=language,
            main_claim=main_claim,
            verdict=verdict.value,
            confidence=confidence,
            short_explanation=explanation,
            support_score=aggregated["support_score"],
            refute_score=aggregated["refute_score"],
            mixed_score=aggregated["mixed_score"],
            sources=sorted(sources, key=lambda s: s.source_score, reverse=True),
            limitations=limitations,
        )

        return write_txt_output(txt, output_path)

    @staticmethod
    def _build_short_explanation(verdict: Verdict, aggregated: dict, classification_reason: str) -> str:
        if verdict == Verdict.TRUE_SUPPORTED:
            return (
                "Afirmația este susținută de dovezile analizate, iar sursele favorabile "
                "sunt mai puternice decât cele contradictorii."
            )
        if verdict == Verdict.FALSE_REFUTED:
            return (
                "Afirmația este infirmată de dovezile analizate, iar sursele de refutare "
                "au o greutate mai mare decât cele de susținere."
            )
        if verdict == Verdict.MIXED_MISLEADING:
            return (
                "Afirmația are susținere doar parțială sau fără context suficient, "
                "iar sursele indică nuanțe importante ori contradicții."
            )
        if verdict == Verdict.OPINION_NOT_FACT_CHECKABLE:
            return classification_reason

        return (
            "Nu au fost găsite suficiente dovezi credibile și relevante pentru a susține "
            "sau infirma clar afirmația."
        )