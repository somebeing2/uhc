"""Rebuild the wide comparison. Preserve the manually maintained review logs."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
R = ROOT / "research"

# ---- wide comparison ----
import pandas as pd
from modules.data_loader import load
from modules import benefit_comparison as bc
cmp = load("comparison")
parts = []
for bt in bc.BENEFIT_TYPES:
    w = bc.wide(cmp, bt); w.insert(0, "benefit_type", bt); parts.append(w)
pd.concat(parts).to_csv(R / "benefit_comparison_wide.csv", index=False)
print("benefit_comparison_wide.csv", sum(len(p) for p in parts))
