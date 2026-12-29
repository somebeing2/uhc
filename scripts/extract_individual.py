"""Extracts the individual workbooks (final versions, 17 Dec 2026) into CSVs used by the group package.
Usage: python scripts/extract_individual.py <folder with Kevin_Joseph_*_Final.xlsx>
Outputs: research/evidence_matrix.csv, research/verification_required.csv, research/individual_source_register.csv,
research/data_feed.csv, data/benefit_comparison.csv (90 cells, status derived from the evidence rows by the published cell rule)."""
import csv, sys, pathlib, re
import openpyxl
ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ROOT.parent / "phase2" / "individual")

def rows(ws, header_row):
    hdr = [str(c.value).strip() if c.value is not None else "" for c in ws[header_row]]
    out = []
    for r in ws.iter_rows(min_row=header_row + 1, values_only=True):
        if r[0] in (None, ""): continue
        out.append({h: ("" if v is None else str(v).strip()) for h, v in zip(hdr, r) if h})
    return hdr, out

def write(path, header, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=header, extrasaction="ignore"); w.writeheader(); w.writerows(data)
    print(path.relative_to(ROOT), len(data))

mx = openpyxl.load_workbook(SRC / "Kevin_Joseph_Comparison_Matrix_Final.xlsx")
_, ev = rows(mx["Evidence"], 3)
ev = [e for e in ev if e.get("#", "").isdigit()]
EVH = ["#", "Case ID", "State", "Scheme", "Criterion", "Criterion name", "Value", "Source ID", "Source date", "Status", "Comment / what would resolve"]
write(ROOT / "research" / "evidence_matrix.csv", EVH, ev)
_, vr = rows(mx["Verification_Required"], 3)
write(ROOT / "research" / "verification_required.csv", list(vr[0].keys()), [v for v in vr if v.get("#", "").isdigit()])

# Matrix cells
m = mx["Matrix"]
cases = []
for c in range(3, 9):
    h = m.cell(3, c).value; cid = h.split()[0]
    cases.append((c, cid, h[len(cid):].strip()))
STATE = {"KA": "Karnataka", "KL": "Kerala", "TN": "Tamil Nadu"}
BTYPE = {"A": "Hospitalisation assurance", "B": "Community NCD programme"}
SHORT = {"KA-A": "AB-ArK", "KL-A": "KASP", "TN-A": "CMCHIS", "KA-B": "Gruha Arogya Yojane", "KL-B": "Amrutham Arogyam", "TN-B": "Makkalai Thedi Maruthuvam (MTM)"}
def cell_status(sts):
    if "Conflict" in sts: return "Conflict"
    if "Unverified" in sts: return "Unverified"
    ver = [s for s in sts if s.startswith("Verified")]
    if "Not found" in sts and not ver: return "Not found"
    if "Verified (secondary)" in sts: return "Verified (secondary)"
    return "Verified (official)"
cells = []
for r in range(4, 19):
    crit, cname = m.cell(r, 1).value, m.cell(r, 2).value
    for c, cid, label in cases:
        sts = [e["Status"] for e in ev if e["Case ID"] == cid and e["Criterion"] == crit]
        srcs = sorted({s.strip() for e in ev if e["Case ID"] == cid and e["Criterion"] == crit for s in e["Source ID"].split(",") if s.strip()}, key=lambda x: int(x[1:]))
        cells.append({"case_id": cid, "state": STATE[cid[:2]], "benefit_type": BTYPE[cid[-1]], "scheme": SHORT[cid], "criterion_id": crit, "criterion": cname,
                      "finding": str(m.cell(r, c).value or ""), "cell_status": cell_status(sts), "evidence_rows": len(sts), "source_ids": ";".join(srcs)})
from collections import Counter
cnt = Counter(x["cell_status"] for x in cells); print("cell statuses", dict(cnt))
write(ROOT / "data" / "benefit_comparison.csv", list(cells[0].keys()), cells)

sr = openpyxl.load_workbook(SRC / "Kevin_Joseph_Source_Register_Final.xlsx")["Source_Register"]
_, srows = rows(sr, 3)
write(ROOT / "research" / "individual_source_register.csv", list(srows[0].keys()), [s for s in srows if re.match(r"S\d+", s["ID"])])
df = openpyxl.load_workbook(SRC / "Kevin_Joseph_Group_Data_Feed_Final.xlsx")["Data_Feed"]
_, drows = rows(df, 3)
# Correct the original workbook wording only when it still matches the reviewed text (S02, A05).
for row in drows:
    if row["Record ID"] == "DF-01":
        row["Who is eligible"] = row["Who is eligible"].replace(
            "other patients can use the scheme on 30 per cent co-payment up to Rs 1.5 lakh a year",
            "for general patients the government benefit is 30% of the package rate, capped at Rs 1.5 lakh per family per year",
        )
write(ROOT / "research" / "data_feed.csv", list(drows[0].keys()), [d for d in drows if d["Record ID"].startswith("DF-")])
