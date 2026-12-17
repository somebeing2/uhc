"""Builds report/Group_A_Final_Report.md (tables filled from the CSVs) and a DOCX version.
PDF: soffice --headless --convert-to pdf --outdir <dir> <docx>.
Usage: python scripts/build_report.py [output_dir_for_docx]"""
import pathlib, re, sys
import pandas as pd
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from modules.data_loader import load
from modules import benefit_comparison as bc

def mdt(df):
    cols = list(df.columns)
    esc = lambda v: str(v).replace("|", "/").replace("\n", " ")
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    lines += ["| " + " | ".join(esc(v) for v in row) + " |" for row in df.itertuples(index=False)]
    return "\n".join(lines)

ind, src, cmp = load("indicators"), load("sources"), load("comparison")
T = {}
r = ind[ind.geography_level == "District"].set_index("indicator_code")
ka5 = ind[(ind.geography == "Karnataka") & (ind.survey_round == "NFHS-5") & (ind.area == "Total")].set_index("indicator_code")
rank = {"INST_BIRTH": "2nd lowest of 30 (lowest: Kalaburagi 88.7%)", "PNC_MOTHER_2D": "3rd lowest of 30", "OOP_DELIVERY_PUBLIC": "4th highest of 30", "HH_INSURANCE": "3rd lowest of 30"}
rows = []
for code, rk in rank.items():
    unit = "Rs" if code.startswith("OOP") else "%"
    kv = ka5.loc[code, "value"] if code in ka5.index else ""
    rows.append([r.loc[code, "indicator_name"], f"{r.loc[code,'value']} {unit}", f"{kv} {unit}" if kv else "-", rk])
T["raichur"] = mdt(pd.DataFrame(rows, columns=["Indicator (NFHS-5, 2019-20)", "Raichur", "Karnataka", "Raichur rank among KA districts"])) + "\n\nSources: S02 (Raichur, Needs confirmation); Karnataka from S01 NFHS-5 column (Verified) and S02 for out-of-pocket (Needs confirmation)."

codes = ["ANC_FIRST_TRI", "ANC4", "MCP_CARD", "INST_BIRTH", "INST_BIRTH_PUBLIC", "PNC_MOTHER_2D", "PNC_CHILD_2D", "HH_INSURANCE"]
short = {"ANC_FIRST_TRI": "ANC in first trimester", "ANC4": "4+ ANC visits", "MCP_CARD": "MCP card (registered pregnancies)", "INST_BIRTH": "Institutional births", "INST_BIRTH_PUBLIC": "Births in public facility", "PNC_MOTHER_2D": "Mother PNC within 2 days", "PNC_CHILD_2D": "Child PNC within 2 days", "HH_INSURANCE": "Household health insurance"}
rows = []
for c in codes:
    row = [short[c]]
    for st in ["Karnataka", "Kerala", "Tamil Nadu"]:
        g = ind[(ind.geography == st) & (ind.indicator_code == c)].set_index(["survey_round", "area"])["value"]
        row.append(f"{g[('NFHS-6','Total')]} (rural {g[('NFHS-6','Rural')]}; NFHS-5 {g[('NFHS-5','Total')]})")
    rows.append(row)
T["state_indicators"] = mdt(pd.DataFrame(rows, columns=["Indicator (%)", "Karnataka", "Kerala", "Tamil Nadu"])) + "\n\nSource: S01, NFHS-6 State Fact Sheets 2023-24 (Verified). Values: NFHS-6 total (rural; NFHS-5 total as printed in the NFHS-6 sheet)."

pw = load("pathway")
T["pathway"] = mdt(pw[["stage_id", "stage_name", "who_helps_offline", "digital_route", "benefit_touchpoint", "evidence_point", "source_ids"]].rename(columns={"stage_id": "Stage", "stage_name": "Name", "who_helps_offline": "Who helps in person", "digital_route": "Digital route", "benefit_touchpoint": "Benefit touchpoint", "evidence_point": "Evidence", "source_ids": "Sources"}))

fp = (ROOT / "docs" / "failure_points.md").read_text(encoding="utf-8")
tbl = [l for l in fp.splitlines() if l.startswith("|")]
fdf = []
for l in tbl[2:]:
    c = [x.strip() for x in l.strip("|").split("|")]
    fdf.append([c[0], c[1].replace("**", ""), c[2], c[4]])
T["failures"] = mdt(pd.DataFrame(fdf, columns=["#", "Failure point (stage)", "Evidence", "Improvement"]))

keyf = ["intended_population", "entitlement_or_amount", "documents", "offline_assisted_route", "transport_link", "status_tracking", "grievance_route", "implementation_evidence"]
for b in bc.BENEFITS:
    sub = cmp[(cmp.benefit == b) & (cmp.field.isin(keyf))].copy()
    sub["value"] = sub["value"] + " [" + sub["verification_status"] + (("; " + sub["source_ids"]).where(sub["source_ids"] != "", "")) + "]"
    w = sub.pivot(index="field", columns="state", values="value").reindex(keyf)[bc.STATES]
    w.insert(0, "Field", [bc.FIELD_LABELS[f] for f in w.index])
    T["cmp_" + b] = mdt(w.reset_index(drop=True))
sc = bc.status_counts(cmp).reset_index()
T["cmp_status"] = mdt(sc) + "\n\nCounts of the 11 fields per benefit and state by verification status."

h = load("help_routes")
T["help"] = mdt(h[["state", "route_type", "name", "contact_or_place", "source_ids", "verification_status"]].rename(columns=str.capitalize))

tl = (ROOT / "research" / "testing_log.md").read_text(encoding="utf-8")
tests = load("test_scenarios")
res = dict(re.findall(r"\| (T\d) \| (PASS|FAIL) \|", tl))
recs = dict(re.findall(r"## (T\d) .*?Records returned \(in order\): ([^\n]+)", tl, flags=re.S))
bnd = dict((k, "Yes" if v.startswith("YES") else "No") for k, v in re.findall(r"## (T\d) .*?Safety boundary shown: ([^\n]+)", tl, flags=re.S))
T["testing"] = mdt(pd.DataFrame([[t.test_id, t.state, t.synthetic_scenario.replace(" (synthetic persona)", ""), t.user_query, recs.get(t.test_id, ""), bnd.get(t.test_id, ""), res.get(t.test_id, "")] for t in tests.itertuples()], columns=["Test", "State", "Scenario (synthetic)", "Query", "Records returned", "Boundary shown", "Result"]))

g = pd.read_csv(ROOT / "research" / "information_gaps.csv", dtype=str).fillna("")
T["gaps"] = mdt(g[["gap_id", "description", "status", "priority"]].rename(columns=str.capitalize))
c = pd.read_csv(ROOT / "research" / "contribution_record.csv", dtype=str).fillna("")
T["contrib"] = mdt(c[["member", "assigned_role", "actual_contribution"]].rename(columns={"member": "Member", "assigned_role": "Role", "actual_contribution": "Actual contribution"}))
T["references"] = "\n".join(f"{i+1}. [{s.source_id}] {s.publisher}. *{s.title}*. {s.publication_date}. {s.url or '(no official URL located)'}. Accessed {s.date_accessed}. Status: {s.verification_status}." for i, s in enumerate(src.itertuples()))
T["source_status"] = mdt(src[["source_id", "title", "evidence_type", "verification_status"]].rename(columns=str.capitalize)) + "\n\n" + "Totals: " + ", ".join(f"{k} {v}" for k, v in src.verification_status.value_counts().items()) + f" (of {len(src)})."
em = pd.read_csv(ROOT / "research" / "evidence_matrix.csv", dtype=str).fillna("")
T["evidence"] = mdt(em[["evidence_id", "pathway_stage", "state_or_level", "finding_or_value", "evidence_type", "source_ids", "verification_status"]].rename(columns=str.capitalize))
dl = pd.read_csv(ROOT / "research" / "decision_log.csv", dtype=str).fillna("")
T["decisions"] = mdt(dl[["decision_id", "decision", "status", "needs_supervisor_confirmation"]].rename(columns=str.capitalize))
ia = ind[(ind.geography_level == "District") | ((ind.geography == "Karnataka") & (ind.area == "Rural"))]
T["ind_annex"] = mdt(ia[["geography", "area", "survey_round", "indicator_name", "value", "unit", "source_id", "verification_status"]].rename(columns=str.capitalize))
rec = load("records")
T["records"] = mdt(rec[["record_id", "title", "state", "source_ids", "verification_status"]].rename(columns=str.capitalize))

src_md = (ROOT / "report" / "report_source.md").read_text(encoding="utf-8")
out = re.sub(r"\{\{TABLE:(\w+)\}\}", lambda m: T[m.group(1)], src_md)
out_md = out.replace("{{PAGEBREAK}}", "").replace("{{IMAGE:docs/journey_map.png}}", "![Figure 1. Journey map](../docs/journey_map.svg)")
(ROOT / "report" / "Group_A_Final_Report.md").write_text(out_md, encoding="utf-8")
print("markdown written", len(out_md.split()), "words")

# ---------------- DOCX
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()
sec = doc.sections[0]
sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
for side in ["left_margin", "right_margin"]: setattr(sec, side, Cm(1.8))
sec.top_margin = sec.bottom_margin = Cm(2.0)
st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10)
for lvl, size in [(1, 15), (2, 12.5), (3, 11)]:
    hs = doc.styles[f"Heading {lvl}"]; hs.font.size = Pt(size); hs.font.color.rgb = RGBColor(0x18, 0x3B, 0x35)

# page numbers in footer
p = sec.footer.paragraphs[0]; run = p.add_run()
for tag, text in [("begin", None), (None, "PAGE"), ("end", None)]:
    if tag:
        el = OxmlElement("w:fldChar"); el.set(qn("w:fldCharType"), tag); run._r.append(el)
    else:
        el = OxmlElement("w:instrText"); el.text = text; run._r.append(el)

def add_inline(par, text):
    parts = re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", text)
    for part in parts:
        if part.startswith("**") and part.endswith("**"): par.add_run(part[2:-2]).bold = True
        elif part.startswith("*") and part.endswith("*") and len(part) > 2: par.add_run(part[1:-1]).italic = True
        else: par.add_run(part)

def add_table(lines):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines if not re.match(r"^\|(\s*-+\s*\|)+\s*$", l.strip())]
    ncol = len(rows[0])
    t = doc.add_table(rows=0, cols=ncol); t.style = "Table Grid"
    fs = Pt(7.5) if ncol >= 6 else Pt(8.5)
    for i, row in enumerate(rows):
        cells = t.add_row().cells
        for j in range(ncol):
            val = row[j] if j < len(row) else ""
            par = cells[j].paragraphs[0]; add_inline(par, val.replace("**", "") if i else val)
            for rr in par.runs:
                rr.font.size = fs
                if i == 0: rr.bold = True
            if i == 0:
                shd = OxmlElement("w:shd"); shd.set(qn("w:fill"), "DCEBE3"); cells[j]._tc.get_or_add_tcPr().append(shd)
    doc.add_paragraph()

lines = out.splitlines(); i = 0
while i < len(lines):
    l = lines[i]
    if l.startswith("{{PAGEBREAK}}"): doc.add_page_break()
    elif l.startswith("{{IMAGE:"):
        doc.add_picture(str(ROOT / l[8:-2]), width=Cm(17))
    elif l.startswith("# "): doc.add_heading(l[2:], level=0)
    elif l.startswith("## "): doc.add_heading(l[3:], level=1)
    elif l.startswith("### "): doc.add_heading(l[4:], level=2)
    elif l.startswith("|"):
        block = []
        while i < len(lines) and lines[i].startswith("|"): block.append(lines[i]); i += 1
        add_table(block); continue
    elif re.match(r"^\s*- ", l): add_inline(doc.add_paragraph(style="List Bullet"), re.sub(r"^\s*- ", "", l))
    elif re.match(r"^\d+\. ", l): add_inline(doc.add_paragraph(style="List Number"), re.sub(r"^\d+\. ", "", l))
    elif l.strip(): add_inline(doc.add_paragraph(), l)
    i += 1
outdir = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "report"
outdir.mkdir(parents=True, exist_ok=True)
doc.save(outdir / "Group_A_Final_Report.docx")
print("docx written", outdir / "Group_A_Final_Report.docx")
