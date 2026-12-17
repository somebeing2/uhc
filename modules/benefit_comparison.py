"""Helpers for the six-case comparison (two benefit types x three states, criteria C01-C15) from Kevin Joseph's matrix."""
from __future__ import annotations
import pandas as pd

BENEFIT_TYPES = ["Hospitalisation assurance", "Community NCD programme"]
STATES = ["Karnataka", "Kerala", "Tamil Nadu"]
CASES = ["KA-A", "KL-A", "TN-A", "KA-B", "KL-B", "TN-B"]
STATUSES = ["Verified (official)", "Verified (secondary)", "Unverified", "Not found", "Conflict"]


def check_identical_criteria(cmp: pd.DataFrame) -> bool:
    """Every case must have the same 15 criteria."""
    sets = cmp.groupby("case_id")["criterion_id"].apply(lambda s: tuple(sorted(s)))
    return len(set(sets)) == 1 and len(sets.iloc[0]) == 15 and set(sets.index) == set(CASES)


def wide(cmp: pd.DataFrame, benefit_type: str, with_status: bool = True) -> pd.DataFrame:
    sub = cmp[cmp["benefit_type"] == benefit_type].copy()
    if with_status:
        sub["cell"] = sub["finding"] + "  [" + sub["cell_status"] + "]"
    else:
        sub["cell"] = sub["finding"]
    sub["col"] = sub["state"] + " - " + sub["scheme"]
    w = sub.pivot_table(index=["criterion_id", "criterion"], columns="col", values="cell", aggfunc="first")
    return w.reset_index()


def status_counts(cmp: pd.DataFrame) -> pd.DataFrame:
    t = pd.crosstab(cmp["case_id"], cmp["cell_status"]).reindex(index=CASES, columns=STATUSES, fill_value=0)
    t.loc["All six"] = t.sum()
    return t
