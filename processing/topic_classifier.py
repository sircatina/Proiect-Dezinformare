def classify_topic(text: str) -> str:
    lowered = text.lower()

    politics_keywords = [
        "guvern", "parlament", "president", "prim-ministru", "alegeri",
        "government", "parliament", "president", "election", "minister"
    ]
    health_keywords = [
        "vaccin", "spital", "boală", "virus", "tratament",
        "vaccine", "hospital", "disease", "virus", "treatment", "who"
    ]
    economy_keywords = [
        "inflație", "economie", "taxe", "bănci",
        "inflation", "economy", "tax", "bank", "gdp"
    ]
    social_keywords = [
        "educație", "școală", "social", "migrație",
        "education", "school", "migration", "society"
    ]

    if any(k in lowered for k in politics_keywords):
        return "politics"
    if any(k in lowered for k in health_keywords):
        return "health"
    if any(k in lowered for k in economy_keywords):
        return "economy"
    if any(k in lowered for k in social_keywords):
        return "social"

    return "general"