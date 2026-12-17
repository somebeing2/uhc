"""Online and offline/assisted help routes by state; offline-first ordering for low digital access."""
from __future__ import annotations
import pandas as pd

ORDER = {"In person": 0, "Phone or helpdesk": 1, "Grievance": 2, "Online": 3}


def routes(hr: pd.DataFrame, state: str = "All", include_online: bool = True) -> pd.DataFrame:
    df = hr if state in ("", "All") else hr[hr["state"] == state]
    if not include_online:
        df = df[df["route_type"] != "Online"]
    return df


def offline_first(hr: pd.DataFrame, state: str = "All") -> pd.DataFrame:
    df = routes(hr, state).copy()
    df["_o"] = df["route_type"].map(ORDER).fillna(9)
    return df.sort_values(["_o", "record_id"]).drop(columns="_o")
