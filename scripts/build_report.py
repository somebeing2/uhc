"""Builds the group brief (report/report_source.md -> report/Group_A_Final_Report.md and .docx) and the standalone
pathway assessment (report/leader_assessment_source.md -> .docx). Tables are filled from the CSVs.
PDF: soffice --headless --convert-to pdf --outdir <dir> <docx>
Usage: python scripts/build_report.py [output_dir]"""
import csv, pathlib, re, sys
import pandas as pd
from docx import Document
from docx.enum.text import WD_COLOR_INDEX, WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Cm, RGBColor
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from modules.data_loader import load
from modules import benefit_comparison as bc
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "report"
OUT.mkdir(parents=True, exist_ok=True)
rcsv = lambda n: pd.read_csv(ROOT / "research" / n, dtype=str).fillna("")
cut = lambda s, n: (s if len(s) <= n else s[: n - 3].rsplit(" ", 1)[0] + "...")

def mdt(df):
    esc = lambda v: str(v).replace("|", "/").replace("\n", " ")
    return "\n".join(["| " + " | ".join(df.columns) + " |", "|" + "---|" * len(df.columns)] + ["| " + " | ".join(esc(v) for v in r) + " |" for r in df.itertuples(index=False)])

def tables():
    T = {}
    ind = load("indicators"); rows = []
    for code in ["SUGAR_W", "SUGAR_M", "BP_W", "BP_M"]:
        sub = ind[ind.indicator_code == code]; row = [sub.indicator_name.iloc[0].split(" (NFHS")[0]]
        for st in bc.STATES:
            g = sub[sub.geography == st].set_index(["survey_round", "area"])["value"]
            row.append(f"{g[('NFHS-6','Total')]} (urban {g[('NFHS-6','Urban')]}, rural {g[('NFHS-6','Rural')]}; NFHS-5 {g[('NFHS-5','Total')]})")
        rows.append(row)
    T["indicators"] = mdt(pd.DataFrame(rows, columns=["Indicator (%), adults 15+", "Karnataka", "Kerala", "Tamil Nadu"])) + "\n\nTable 1. Source: S46, NFHS-6 State Fact Sheets 2023-24 (Verified); indicators 80, 83, 86 and 89. NFHS-5 totals as printed in the NFHS-6 sheets."
    pw = load("pathway")
    T["pathway_current"] = mdt(pw[["stage_id", "stage_name", "who_helps_offline", "citizen_digital_access", "staff_digital_access", "evidence_status", "source_ids"]].set_axis(["Step", "Name", "Who helps in person", "Citizen digital access", "Staff digital access", "Evidence status", "Sources"], axis=1)) + "\n\nTable 2. Current pathway (data/pathway.csv)."
    T["failures"] = mdt(rcsv("failure_points.csv").set_axis(["ID", "Step", "Failure point", "Evidence", "Sources", "Status"], axis=1)) + "\n\nTable 3. Failure points."
    im = rcsv("improvements.csv")
    T["improvements"] = mdt(im[["rank", "id", "improvement", "addresses", "responsible_institution", "link_to_recommendations", "expected_effect_hypothesis"]].set_axis(["Rank", "ID", "Improvement", "Addresses", "Responsible institution", "Links", "Expected effect (hypothesis)"], axis=1)) + "\n\nTable 4. Five prioritised improvements with responsible institutions."
    cmp = load("comparison"); crit = {"C03": "Eligibility", "C04": "Documents", "C06": "Application channels", "C08": "Assistance (offline)", "C11": "Grievance routes"}
    rows = []
    for cid in bc.CASES:
        sub = cmp[cmp.case_id == cid].set_index("criterion_id")
        rows.append([f"{cid} {sub.scheme.iloc[0]}"] + [cut(sub.loc[c, "finding"], 150) + f" ({sub.loc[c, 'cell_status']})" for c in crit])
    T["comparison_summary"] = mdt(pd.DataFrame(rows, columns=["Case"] + list(crit.values()))) + "\n\nTable 5. Six-case comparison on the five criteria named in the task sheet (findings shortened; full text with source IDs in data/benefit_comparison.csv)."
    st = bc.status_counts(cmp).reset_index().rename(columns={"index": "Case", "case_id": "Case"})
    T["status_counts"] = mdt(st)
    rec = load("records")
    T["records"] = mdt(rec[["record_id", "title", "state", "journey_stage", "verification_status", "source_ids"]].set_axis(["ID", "Record", "State", "Stage", "Status", "Sources"], axis=1)) + "\n\nTable 6. Navigation records in the prototype."
    log = (ROOT / "research" / "testing_log.md").read_text(encoding="utf-8")
    tests = re.findall(r"## (T\d) - (.+?)\n.*?Records returned \(in order\): (.*?)\n.*?\*\*Result: (PASS|FAIL)\*\*", log, re.S)
    T["tests"] = mdt(pd.DataFrame([[a, b, c, d] for a, b, c, d in tests], columns=["Test", "Synthetic scenario", "Records returned", "Result"])) + "\n\nTable 7. Synthetic walkthroughs (research/testing_log.md)."
    T["recommendations"] = mdt(rcsv("recommendations.csv").set_axis(["ID", "Recommendation", "Finding", "Institution that could act", "Expected effect (hypothesis)"], axis=1)) + "\n\nTable 8. Recommendations and responsible institutions."
    src = load("sources")
    T["sources_summary"] = mdt(src[["source_id", "title", "publisher", "verification_status"]].assign(title=lambda d: d.title.map(lambda s: cut(s, 90))).set_axis(["ID", "Title", "Publisher", "Status"], axis=1)) + f"\n\nCounts: " + ", ".join(f"{k} {v}" for k, v in src.verification_status.value_counts().items()) + f" (total {len(src)})."
    vc = src.verification_status.value_counts()
    origin = src.origin.map(lambda o: "Individual register (S01-S45)" if o.startswith("Individual") else "Group additions (S46-S51)")
    T["sources_counts"] = mdt(pd.crosstab(origin, src.verification_status).reset_index().rename(columns={"origin": "Part of register"})) + f"\n\nTotal {len(src)} sources: " + ", ".join(f"{k} {v}" for k, v in vc.items()) + ". Full register with URLs, dates and notes: research/source_register.csv; full references in section 16."
    dl = rcsv("decision_log.csv"); dl = dl[~dl.status.str.startswith("Superseded")]
    T["decisions"] = mdt(dl[["decision_id", "decision", "status", "needs_supervisor_confirmation"]].set_axis(["ID", "Decision", "Status", "Supervisor confirmation"], axis=1)) + "\n\nDecisions DEC01-DEC11 (maternal draft) are kept in research/decision_log.csv as superseded."
    gp = rcsv("information_gaps.csv")
    T["gaps"] = mdt(gp[["gap_id", "case_or_area", "status", "priority", "what_would_resolve"]].set_axis(["ID", "Area", "Status", "Priority", "Review finding and next check"], axis=1))
    files = [["Consolidated brief", "report/Group_A_Final_Report.md"], ["Pathway assessment source", "report/leader_assessment_source.md"],
             ["Presentation and notes", "presentation/Group_A_Presentation.md"], ["Prototype", "app.py, modules/, data/"],
             ["Data template", "data/data_template.csv, docs/data_template.md"], ["Test log", "research/testing_log.md"],
             ["Technical handover", "docs/technical_handover.md"], ["Source register", "research/source_register.csv"],
             ["Public evidence review", "research/verification_update.md"], ["Journey maps", "docs/journey_map.md"]]
    T["files"] = mdt(pd.DataFrame(files, columns=["Item", "File"]))
    refs = []
    for r in src.itertuples():
        date = r.publication_date if r.publication_date and r.publication_date.lower() not in ("undated", "") else "n.d."
        refs.append(f"{r.publisher}. ({cut(date, 40)}). {r.title}. {r.url} (accessed {r.date_accessed}). [{r.source_id}; {r.verification_status}]")
    T["REFERENCES"] = "\n\n".join(refs)
    review = (ROOT / "research/verification_update.md").read_text()
    T["updates"] = "\n\n".join(re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1 (\2)", line[2:])
                                   for line in review.splitlines() if line.startswith("- **A"))
    return T

# ---------- markdown -> docx ----------
def add_runs(p, text, size=None):
    parts = re.split(r"(\*\*.+?\*\*|\[\[.+?\]\])", text)
    for part in parts:
        if not part: continue
        if part.startswith("**"):
            r = p.add_run(part[2:-2]); r.bold = True
        elif part.startswith("[["):
            r = p.add_run("[" + part[2:-2] + "]"); r.bold = True; r.font.highlight_color = WD_COLOR_INDEX.YELLOW
        else:
            r = p.add_run(part)
        if size: r.font.size = Pt(size)

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr(); s = OxmlElement("w:shd"); s.set(qn("w:val"), "clear"); s.set(qn("w:color"), "auto"); s.set(qn("w:fill"), hexcolor); tcPr.append(s)

def page_number(par):
    r = par.add_run()
    for t, v in [("begin", None), (None, "PAGE"), ("end", None)]:
        if t: e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), t)
        else: e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = v
        r._r.append(e)

def render(md, out_docx, header_text, base=10, tsize=7.5):
    doc = Document()
    for s in doc.sections:
        s.page_width = Cm(21)
        s.page_height = Cm(29.7)
        s.top_margin = s.bottom_margin = Cm(1.8); s.left_margin = s.right_margin = Cm(1.9)
        s.header.paragraphs[0].text = header_text; s.header.paragraphs[0].runs[0].font.size = Pt(8)
        fp = s.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER; page_number(fp)
    st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(base)
    st.paragraph_format.space_after = Pt(4)
    for lvl, sz in [(1, 15), (2, 12.5), (3, 11)]:
        hs = doc.styles[f"Heading {lvl}"]; hs.font.size = Pt(sz); hs.font.color.rgb = RGBColor(0x18, 0x3B, 0x35); hs.font.name = "Calibri"
    md = re.sub(r"\[Project repository\]\((https://[^)]+)\)", r"\1", md)
    lines = md.split("\n"); i = 0; first = True
    while i < len(lines):
        l = lines[i]
        if l.strip() == "\\pagebreak": doc.add_page_break(); i += 1; continue
        if l.startswith("# ") and first:
            p = doc.add_paragraph(); r = p.add_run(l[2:]); r.bold = True; r.font.size = Pt(19); r.font.color.rgb = RGBColor(0x18, 0x3B, 0x35); first = False; i += 1; continue
        m = re.match(r"^(#{1,3}) (.*)", l)
        if m: doc.add_heading(m.group(2), level=len(m.group(1))); i += 1; continue
        m = re.match(r"^!\[(.*?)\]\((.*?)\)", l)
        if m:
            path = ROOT / m.group(2)
            if path.exists():
                from PIL import Image
                w, h = Image.open(path).size
                width = Cm(min(15.0, 13.5 * w / h))
                doc.add_picture(str(path), width=width); doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                # Keep both journeys readable in a fresh checkout without local Mermaid PNGs.
                proposed = "fig9_" in path.name
                steps = load("pathway")
                for step in steps.itertuples():
                    content = step.proposed_change if proposed else step.who_helps_offline
                    doc.add_paragraph(f"{step.stage_id} · {step.stage_name} — {content}")
            cp = doc.add_paragraph(); add_runs(cp, m.group(1), size=8.5); cp.runs[0].italic = True
            i += 1; continue
        if l.startswith("|"):
            tl = []
            while i < len(lines) and lines[i].startswith("|"): tl.append(lines[i]); i += 1
            cells = [[c.strip() for c in x.strip().strip("|").split("|")] for x in tl if not re.match(r"^\|(\s*-+\s*\|)+\s*$", x.replace("---", "-"))]
            cells = [c for c in cells if not all(set(x) <= {"-"} for x in c)]
            ncol = len(cells[0]); t = doc.add_table(rows=len(cells), cols=ncol); t.style = "Table Grid"
            widths = {
                "Review finding and next check": [1.2, 2.6, 2.0, 1.7, 9.7],
                "Failure point": [1.0, 2.3, 4.2, 5.0, 2.0, 2.7],
                "Responsible institution": [1.0, 0.9, 5.3, 1.6, 3.2, 1.7, 3.5],
                "Synthetic scenario": [1.3, 7.0, 7.0, 1.9],
                "Institution that could act": [1.1, 6.1, 2.0, 3.8, 4.2],
            }
            width = next((widths[h] for h in cells[0] if h in widths), None)
            if width and len(width) == ncol:
                t.autofit = False
                for col, size in zip(t.columns, width):
                    col.width = Cm(size)
                    for cell in col.cells:
                        cell.width = Cm(size)
            for ri, row in enumerate(cells):
                props = t.rows[ri]._tr.get_or_add_trPr()
                props.append(OxmlElement("w:cantSplit"))
                if ri == 0:
                    props.append(OxmlElement("w:tblHeader"))
                for ci in range(ncol):
                    c = t.cell(ri, ci); c.text = ""; p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
                    add_runs(p, row[ci] if ci < len(row) else "", size=tsize)
                    if ri == 0: p.runs[0].bold = True if p.runs else None; shade(c, "DDEBE4")
            doc.add_paragraph().paragraph_format.space_after = Pt(0)
            continue
        m = re.match(r"^(\s*)- (.*)", l)
        if m:
            p = doc.add_paragraph(style="List Bullet 2" if len(m.group(1)) >= 2 else "List Bullet"); add_runs(p, m.group(2)); p.paragraph_format.space_after = Pt(2); i += 1; continue
        m = re.match(r"^\d+\. (.*)", l)
        if m:
            p = doc.add_paragraph(); p.paragraph_format.left_indent = Cm(0.6); p.paragraph_format.first_line_indent = Cm(-0.5); add_runs(p, l.strip()); p.paragraph_format.space_after = Pt(2); i += 1; continue
        if l.strip():
            p = doc.add_paragraph(); add_runs(p, l)
        i += 1
    doc.save(out_docx); print(out_docx)

T = tables()
def fill(src):
    for k, v in T.items():
        src = src.replace("{{TABLE:" + k + "}}", v).replace("{{" + k + "}}", v)
    assert "{{" not in src, re.findall(r"\{\{.*?\}\}", src)
    return src
md = fill((ROOT / "report" / "report_source.md").read_text(encoding="utf-8"))
def for_github(text):
    # Mermaid source lives in git. PNGs are local assets for the document export.
    def diagram(match):
        source = (ROOT / match.group(2)).with_suffix(".mmd").read_text()
        source = "\n".join(line for line in source.splitlines() if not line.startswith("%%"))
        source = source.replace("<br/>", " · ").replace("<b>", "").replace("</b>", "")
        return match.group(1) + "\n\n" + chr(96)*3 + "mermaid\n" + source + "\n" + chr(96)*3
    return re.sub(r"^!\[(.*?)\]\((docs/maps/[^)]+\.png)\)$", diagram, text.replace("\\pagebreak", "---"), flags=re.M)

(ROOT / "report" / "Group_A_Final_Report.md").write_text(for_github(md), encoding="utf-8")
render(md, OUT / "Group_A_Final_Report.docx", "Group A | Inclusive UHC and Digital Access | Consolidated brief | 29 December 2026", base=10.5, tsize=8)
la = ROOT / "report" / "leader_assessment_source.md"
if la.exists():
    md2 = fill(la.read_text(encoding="utf-8"))
    render(md2, OUT / "Pathway_Assessment_Diabetes_Follow-up.docx", "Group A | Pathway assessment: Karnataka diabetes follow-up | 29 December 2026", base=11.5, tsize=9)
