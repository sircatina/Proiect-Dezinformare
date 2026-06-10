def format_result_txt(
    input_type: str,
    language: str,
    main_claim: str,
    verdict: str,
    confidence: str,
    short_explanation: str,
    support_score: int,
    refute_score: int,
    mixed_score: int,
    sources: list,
    limitations: list[str],
) -> str:
    lines = [
        f"Input type: {input_type}",
        f"Language: {language}",
        "",
        "Main claim:",
        f"\"{main_claim}\"",
        "",
        "Verdict:",
        verdict,
        "",
        "Confidence:",
        confidence,
        "",
        "Short explanation:",
        short_explanation,
        "",
        "Evidence summary:",
        f"- Supporting evidence score: {support_score}",
        f"- Refuting evidence score: {refute_score}",
        f"- Mixed evidence score: {mixed_score}",
        "",
        "Top sources considered:",
    ]

    if not sources:
        lines.append("No sources were successfully analyzed.")
    else:
        for idx, source in enumerate(sources[:5], start=1):
            lines.append(
                f"{idx}. [{source.source_score}] {source.title or 'Untitled'} | "
                f"stance={source.stance.value} | "
                f"author={source.author or 'Unknown'} | "
                f"url={source.url}"
            )

    lines.append("")
    lines.append("Limitations:")
    if not limitations:
        lines.append("- None.")
    else:
        for limitation in limitations:
            lines.append(f"- {limitation}")

    return "\n".join(lines)