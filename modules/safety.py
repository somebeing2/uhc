"""Safety boundaries. The prototype gives navigation and benefit information only.
It never diagnoses, assesses risk or chooses a clinical destination."""
from __future__ import annotations
import re

EMERGENCY_NUMBER = "108"  # verified for Karnataka (S08), Kerala (S16) and Tamil Nadu (S09)

SAFETY_TEXT = (
    "This tool gives information about services and benefits only. It does not diagnose, "
    "judge how serious a problem is, or choose a hospital. Follow the advice of your ASHA, "
    "ANM, nurse or doctor. In an emergency, call 108 or go to the nearest government health facility."
)

CLINICAL_BOUNDARY_TEXT = (
    "This question needs a health worker or doctor. The app cannot tell you whether a symptom is "
    "dangerous or which hospital to go to. Contact your ASHA, ANM or medical officer now. If it is "
    "an emergency, call 108."
)

# Words that suggest the user wants a clinical judgement or a destination decision.
_CLINICAL_PATTERNS = [
    r"\bwhich hospital\b", r"\bwhere should i go\b", r"\bshould i go\b", r"\bis it (serious|dangerous|normal)\b",
    r"\bdiagnos", r"\bbleed", r"\bpain\b", r"\bfever\b", r"\bfit(s)?\b", r"\bconvuls", r"\bswelling\b",
    r"\bheadache\b", r"\bblurred\b", r"\bnot moving\b", r"\bbaby not feeding\b", r"\bhow risky\b",
    r"\bam i high.?risk\b", r"\bwhat medicine\b", r"\bdose\b",
]


def needs_clinical_boundary(query: str) -> bool:
    """True when a query asks for a clinical judgement or for the app to choose a facility."""
    q = (query or "").lower()
    return any(re.search(p, q) for p in _CLINICAL_PATTERNS)


def boundary_message(query: str) -> str | None:
    return CLINICAL_BOUNDARY_TEXT if needs_clinical_boundary(query) else None
