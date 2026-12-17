"""Administrative referral navigation. It never selects a destination or urgency."""
from __future__ import annotations
import pandas as pd
from .safety import CLINICAL_BOUNDARY_TEXT

REFERRAL_SCOPE = (
    "Use this checklist only after a health worker or doctor has advised a referral. "
    "The destination and urgency are always decided by them, not by this app."
)


def checklist(table: pd.DataFrame) -> list[str]:
    return [f"{r.step_id}. {r.step}" for r in table.itertuples()]


def guidance(table: pd.DataFrame, referral_advised_by_clinician: bool) -> dict:
    if not referral_advised_by_clinician:
        return {"scope": REFERRAL_SCOPE, "message": CLINICAL_BOUNDARY_TEXT, "steps": []}
    return {"scope": REFERRAL_SCOPE, "message": "", "steps": checklist(table)}
