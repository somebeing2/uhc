"""Safety boundaries. The prototype gives navigation and benefit information only.
It never diagnoses, reads test results, advises on medicines or doses, or chooses a clinical destination."""
from __future__ import annotations
import re

EMERGENCY_NUMBER = "108"  # Karnataka (S47), Kerala (S48) and Tamil Nadu (S49) in research/source_register.csv

SAFETY_TEXT = (
    "This tool gives information about health services and benefits only. It does not diagnose, read blood sugar or "
    "blood pressure results, advise on medicines or doses, or choose a hospital. Follow the advice of your ASHA, CHO, "
    "nurse or doctor. In an emergency, call 108 or go to the nearest government hospital."
)

CLINICAL_BOUNDARY_TEXT = (
    "This question needs a health worker or doctor. The app cannot tell you whether a reading or symptom is "
    "dangerous, what medicine or dose to take, or which hospital to go to. Contact your ASHA, the Ayushman Arogya "
    "Mandir or your doctor. If it is an emergency, call 108."
)

_CLINICAL_PATTERNS = [
    r"\bwhich hospital\b", r"\bwhere should i go\b", r"\bshould i go\b", r"\bis (it|this|my .*) (serious|dangerous|normal|high|low)\b",
    r"\bdangerous\b", r"\bdiagnos", r"\bsugar (level|reading)\b", r"\bglucose (level|reading)\b", r"\bbp (reading|level)\b",
    r"\bdose\b", r"\bdosage\b", r"\bhow much insulin\b", r"\bwhat medicine\b", r"\bwhich (tablet|medicine)\b", r"\bstop (taking|my) (medicine|tablets|insulin)\b",
    r"\bchest pain\b", r"\bpain\b", r"\bfaint", r"\bunconscious\b", r"\bwound\b", r"\bblurred\b", r"\bswelling\b", r"\bhow risky\b",
]


def needs_clinical_boundary(query: str) -> bool:
    """True when a query asks for a clinical judgement or for the app to choose a facility."""
    q = (query or "").lower()
    return any(re.search(p, q) for p in _CLINICAL_PATTERNS)


def boundary_message(query: str) -> str | None:
    return CLINICAL_BOUNDARY_TEXT if needs_clinical_boundary(query) else None
