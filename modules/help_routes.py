"""Online and offline/assisted help routes by state."""
from __future__ import annotations
import pandas as pd


def routes(table: pd.DataFrame, state: str, include_online: bool = True) -> pd.DataFrame:
    df = table[table["state"] == state]
    if not include_online:
        df = df[df["route_type"] != "Online"]
    return df


def offline_first(table: pd.DataFrame, state: str) -> pd.DataFrame:
    """Assisted/in-person and phone routes first, online last (for users with limited digital access)."""
    df = routes(table, state).copy()
    order = {"Assisted (in person)": 0, "Phone (emergency)": 1, "Facility service": 2}
    df["_o"] = df["route_type"].map(order).fillna(3)
    return df.sort_values(["_o", "route_id"]).drop(columns="_o")
