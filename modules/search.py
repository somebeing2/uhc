"""Plain keyword search over the navigation records (no ranking model, no clinical logic)."""
from __future__ import annotations
import re
import pandas as pd

SEARCH_FIELDS = ["title", "plain_language_summary", "what_you_can_do", "journey_stage", "offline_assisted_route", "online_route", "state"]
SYNONYMS = {
    "register": ["registration", "rch", "mother card", "picme", "check-up"],  # registration and first check-up go together (R01 -> R02)
    "registration": ["register", "rch", "picme"],
    "tracking": ["picme", "rch", "track"],
    "anc": ["antenatal", "check-up", "pmsma"],
    "checkup": ["antenatal", "check-up", "pmsma"],
    "cash": ["jsy", "rs", "maternity benefit"],
    "money": ["jsy", "cash", "maternity benefit"],
    "free": ["jssk"],
    "ambulance": ["108", "transport", "vehicle"],
    "transport": ["108", "vehicle", "drop-back", "mathruyanam", "nagu magu"],
    "referral": ["referral", "extra care", "high-risk"],
    "high": ["high-risk", "extra care"],
    "risk": ["high-risk", "extra care"],
    "after": ["postnatal", "follow-up"],
    "newborn": ["postnatal", "newborn"],
    "phone": ["108", "1056", "helpdesk"],
}
STOP = {"the", "a", "an", "is", "what", "how", "my", "i", "to", "do", "does", "for", "in", "of", "about", "and", "which", "can", "me", "no"}


def _terms(query: str) -> list[str]:
    words = [w for w in re.findall(r"[a-z0-9\-]+", (query or "").lower()) if w not in STOP]
    out = list(words)
    for w in words:
        out += SYNONYMS.get(w, [])
    return out


def search_records(records: pd.DataFrame, query: str = "", state: str = "All") -> pd.DataFrame:
    """Return matching records with a simple hit score. State 'All' keeps everything;
    a specific state also keeps records marked 'All three states'."""
    df = records.copy()
    if state and state != "All":
        df = df[(df["state"] == state) | (df["state"] == "All three states")]
    terms = _terms(query)
    if not terms:
        return df.assign(score=0)
    text = df[SEARCH_FIELDS].agg(" ".join, axis=1).str.lower()
    score = sum(text.str.contains(re.escape(t), regex=True).astype(int) for t in terms)
    df = df.assign(score=score)
    return df[df["score"] > 0].sort_values(["score", "record_id"], ascending=[False, True])
