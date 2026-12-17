"""Loads the CSV tables and resolves source IDs to the master source register."""
from __future__ import annotations
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
RESEARCH_DIR = ROOT / "research"

TABLES = {
    "records": DATA_DIR / "navigation_records.csv",
    "comparison": DATA_DIR / "benefit_comparison.csv",
    "help_routes": DATA_DIR / "help_routes.csv",
    "pathway": DATA_DIR / "pathway.csv",
    "referral_checklist": DATA_DIR / "referral_checklist.csv",
    "facility_types": DATA_DIR / "facility_types.csv",
    "indicators": DATA_DIR / "indicators.csv",
    "test_scenarios": DATA_DIR / "test_scenarios.csv",
    "sources": RESEARCH_DIR / "source_register.csv",
}


def load(name: str) -> pd.DataFrame:
    """Return a table by short name, with blanks as empty strings."""
    path = TABLES[name]
    return pd.read_csv(path, dtype=str).fillna("")


def split_ids(value: str) -> list[str]:
    return [x.strip() for x in str(value).split(";") if x.strip()]


def resolve_sources(ids: str | list[str], sources: pd.DataFrame | None = None) -> pd.DataFrame:
    """Rows of the source register for 'S01;S04' style IDs, in the order given."""
    if sources is None:
        sources = load("sources")
    wanted = split_ids(ids) if isinstance(ids, str) else list(ids)
    found = sources[sources["source_id"].isin(wanted)].copy()
    found["_order"] = found["source_id"].map({s: i for i, s in enumerate(wanted)})
    return found.sort_values("_order").drop(columns="_order")
