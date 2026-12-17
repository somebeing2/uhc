"""Administrative referral guidance for AB-ArK hospital care. It never selects a destination."""
from __future__ import annotations
import pandas as pd

REFERRAL_SCOPE = ("This checklist explains paperwork and help routes after a doctor has referred you. "
                  "It does not decide whether you need a referral or where to go.")
CLINICAL_BOUNDARY_TEXT = "Only a doctor or health worker can decide whether you need hospital care."


def checklist(rc: pd.DataFrame) -> list[str]:
    return [f"{r.step}. {r.what_to_do} [{r.source_ids}; {r.verification_status}]" for r in rc.itertuples()]


def guidance(rc: pd.DataFrame, referred_by_clinician: bool) -> tuple[str, list[str]]:
    if not referred_by_clinician:
        return CLINICAL_BOUNDARY_TEXT + " Ask your ASHA or the Ayushman Arogya Mandir.", []
    return REFERRAL_SCOPE, checklist(rc)
