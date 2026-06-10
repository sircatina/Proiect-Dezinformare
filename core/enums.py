from enum import Enum

class InputType(str, Enum):
    TEXT = "text"
    URL = "url"
    ARTICLE = "article"

class Verdict(str, Enum):
    TRUE_SUPPORTED = "True / Supported"
    FALSE_REFUTED = "False / Refuted"
    MIXED_MISLEADING = "Mixed / Misleading"
    NOT_ENOUGH_EVIDENCE = "Not enough evidence"
    OPINION_NOT_FACT_CHECKABLE = "Opinion / not fact-checkable"

class Stance(str, Enum):
    SUPPORT = "support"
    REFUTE = "refute"
    MIXED = "mixed"
    IRRELEVANT = "irrelevant"
    UNKNOWN = "unknown"

class SourceStrength(str, Enum):
    STRONG = "strong"
    MEDIUM = "medium"
    WEAK = "weak"