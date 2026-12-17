"""Two-benefit (JSSK, JSY) x three-state comparison with identical fields."""
from __future__ import annotations
import pandas as pd

BENEFITS = ["JSSK", "JSY"]
STATES = ["Karnataka", "Kerala", "Tamil Nadu"]
FIELD_LABELS = {
    "intended_population": "Who it is for",
    "entitlement_or_amount": "What you get",
    "eligibility_conditions": "Conditions",
    "documents": "Documents",
    "offline_assisted_route": "In-person / assisted route",
    "online_route": "Online route",
    "transport_link": "Transport",
    "status_tracking": "Status tracking",
    "grievance_route": "Complaints / grievance",
    "state_variation": "State variation",
    "implementation_evidence": "Implementation evidence",
}


def check_identical_fields(cmp: pd.DataFrame) -> bool:
    sets = cmp.groupby(["benefit", "state"])["field"].apply(lambda s: tuple(sorted(s)))
    return set(cmp["benefit"]) == set(BENEFITS) and set(cmp["state"]) == set(STATES) and sets.nunique() == 1 and len(sets) == 6


def wide(cmp: pd.DataFrame, benefit: str, with_status: bool = True) -> pd.DataFrame:
    """Fields as rows, states as columns, for one benefit."""
    sub = cmp[cmp["benefit"] == benefit].copy()
    if with_status:
        sub["value"] = sub["value"] + "  [" + sub["verification_status"] + "; " + sub["source_ids"].replace("", "no source") + "]"
    out = sub.pivot(index="field", columns="state", values="value").reindex(list(FIELD_LABELS)).reindex(columns=STATES)
    out.index = [FIELD_LABELS[i] for i in out.index]
    return out


def status_counts(cmp: pd.DataFrame) -> pd.DataFrame:
    return cmp.pivot_table(index=["benefit", "state"], columns="verification_status", values="field", aggfunc="count", fill_value=0)
