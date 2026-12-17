"""Draws the one-page journey map (docs/journey_map.svg and .png) from data/pathway.csv."""
import pathlib, sys, textwrap
import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["svg.fonttype"] = "none"
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from modules.data_loader import load

pw = load("pathway")
fig, ax = plt.subplots(figsize=(16, 9))
ax.set_xlim(0, 16); ax.set_ylim(0, 9); ax.axis("off")
ax.text(8, 8.6, "Maternal and newborn journey - rural Raichur, Karnataka (prototype map)", ha="center", fontsize=16, weight="bold", color="#183B35")
ax.text(8, 8.2, "Rows: what the person needs | who helps in person | digital route | benefit touchpoint | main failure risk", ha="center", fontsize=10, color="#4A5A55")
w, gap, x0 = 2.05, 0.18, 0.25
rows = [("what_the_person_needs", "#E8F1EC", "Needs"), ("who_helps_offline", "#FFF3D6", "In person"), ("digital_route", "#E6EEFB", "Digital"), ("benefit_touchpoint", "#F3E8F7", "Benefit"), ("failure_risk", "#FBE4E4", "Risk")]
for i, r in enumerate(pw.itertuples()):
    x = x0 + i * (w + gap)
    ax.add_patch(FancyBboxPatch((x, 7.0), w, 0.9, boxstyle="round,pad=0.03", fc="#183B35", ec="none"))
    ax.text(x + w / 2, 7.45, "\n".join(textwrap.wrap(f"{r.stage_id} {r.stage_name}", 20)), ha="center", va="center", color="white", fontsize=9, weight="bold")
    if i < len(pw) - 1:
        ax.annotate("", xy=(x + w + gap, 7.45), xytext=(x + w, 7.45), arrowprops=dict(arrowstyle="->", color="#183B35"))
    for j, (col, colr, _) in enumerate(rows):
        y = 5.75 - j * 1.3
        ax.add_patch(FancyBboxPatch((x, y), w, 1.15, boxstyle="round,pad=0.02", fc=colr, ec="#C8D8CF"))
        ax.text(x + 0.06, y + 1.08, "\n".join(textwrap.wrap(str(getattr(r, col)), 30)[:6]), ha="left", va="top", fontsize=6.6)
ax.text(8, 0.12, "Safety: the prototype never diagnoses or chooses a facility. Emergency: 108. Sources: data/pathway.csv (S01, S02, S04, S06, S08-S12). Raichur values from NFHS-5 need confirmation.", ha="center", fontsize=8, color="#7A2E2E")
out = ROOT / "docs"
fig.savefig(out / "journey_map.svg", bbox_inches="tight")
fig.savefig(out / "journey_map.png", dpi=150, bbox_inches="tight")
print("journey map written")
