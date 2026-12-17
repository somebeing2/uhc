"""Plain keyword search over the navigation records (no ranking model, no clinical logic)."""
from __future__ import annotations
import re
import pandas as pd

SEARCH_FIELDS = ["title", "plain_language_summary", "what_you_can_do", "journey_stage", "offline_assisted_route", "online_route",
                 "state", "benefit", "documents_needed", "grievance_route", "who_is_eligible", "how_to_apply"]
SYNONYMS = {
    "diabetes": ["ncd", "screening", "gruha arogya", "glucose"], "sugar": ["diabetes", "ncd", "glucose"], "bp": ["blood pressure", "hypertension", "ncd"],
    "medicines": ["medicine", "drug", "free medicines"], "medicine": ["medicines", "drug"], "tablets": ["medicines"], "refill": ["medicines", "follow-up"],
    "hospital": ["hospitalisation", "hospital treatment", "empanelled"], "insurance": ["assurance", "hospital treatment", "cover"],
    "card": ["arkid", "id card", "ration card"], "documents": ["aadhaar", "ration card", "pds", "income certificate"],
    "complain": ["grievance", "complaint", "helpline"], "complaint": ["grievance", "helpline"], "grievance": ["complaint", "helpline"],
    "help": ["helpline", "104", "1056"], "phone": ["helpline", "104", "1056"], "referral": ["referral", "taluk", "district hospital"],
    "follow": ["follow-up"], "followup": ["follow-up"], "screening": ["screened", "screen"], "income": ["income certificate", "income"],
    "internet": ["in person", "kiosk", "helpline"], "online": ["portal", "online"],
}
STOP = {"the", "a", "an", "is", "what", "how", "my", "i", "to", "do", "does", "for", "in", "of", "about", "and", "which", "can", "me", "no", "after", "get", "where"}


def _terms(query: str) -> list[str]:
    words = [w for w in re.findall(r"[a-z0-9\-]+", (query or "").lower()) if w not in STOP]
    out = list(words)
    for w in words:
        out += SYNONYMS.get(w, [])
    return out


def search_records(records: pd.DataFrame, query: str = "", state: str = "All") -> pd.DataFrame:
    """Return matching records with a simple hit score. State 'All' keeps everything."""
    df = records.copy()
    if state and state != "All":
        df = df[df["state"] == state]
    terms = _terms(query)
    if not terms:
        return df.assign(score=0)
    text = df[SEARCH_FIELDS].agg(" ".join, axis=1).str.lower()
    score = sum(text.str.contains(re.escape(t), regex=True).astype(int) for t in terms)
    df = df.assign(score=score)
    return df[df["score"] > 0].sort_values(["score", "record_id"], ascending=[False, True])
