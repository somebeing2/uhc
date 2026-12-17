"""Builds the six-slide deck (python-pptx). Usage: python scripts/build_slides.py [output_dir]"""
import pathlib, sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
ROOT = pathlib.Path(__file__).resolve().parents[1]
GREEN, DARK, MUTED, LIGHT, AMBER, RED = RGBColor(0x18,0x3B,0x35), RGBColor(0x1F,0x29,0x26), RGBColor(0x4A,0x5A,0x55), RGBColor(0xE8,0xF1,0xEC), RGBColor(0xB7,0x79,0x1F), RGBColor(0x9B,0x2C,0x2C)
prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]

def box(s, x, y, w, h, text="", size=16, bold=False, color=DARK, fill=None, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    shp = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)) if fill else s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if fill:
        shp.fill.solid(); shp.fill.fore_color.rgb = fill; shp.line.fill.background()
    tf = shp.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.12)
    lines = text if isinstance(text, list) else [text]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = ln; r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color; r.font.name = "Calibri"
        p.space_after = Pt(8); p.line_spacing = 1.1
    return shp

def header(s, title, kicker):
    box(s, 0, 0, 13.333, 0.12, fill=GREEN)
    box(s, 0.6, 0.35, 12, 0.4, kicker.upper(), 12, True, AMBER)
    box(s, 0.6, 0.7, 12.2, 0.9, title, 28, True, GREEN)

def footer(s, text, n):
    box(s, 0.6, 7.0, 11.5, 0.35, text, 10, False, MUTED)
    box(s, 12.3, 7.0, 0.6, 0.35, str(n), 10, False, MUTED, align=PP_ALIGN.RIGHT)

def table(s, x, y, w, rows, col_w, size=11, row_h=0.4):
    t = s.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w), Inches(row_h * len(rows))).table
    for j, cw in enumerate(col_w): t.columns[j].width = Inches(cw)
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j); c.text = val
            for p in c.text_frame.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(size); r.font.name = "Calibri"; r.font.bold = (i == 0 or j == 0); r.font.color.rgb = RGBColor(255,255,255) if i == 0 else DARK
            c.fill.solid(); c.fill.fore_color.rgb = GREEN if i == 0 else (LIGHT if i % 2 else RGBColor(255,255,255))
    return t

def notes(s, text): s.notes_slide.notes_text_frame.text = text

# 1 Title
s = prs.slides.add_slide(BLANK)
box(s, 0, 0, 13.333, 7.5, fill=GREEN)
box(s, 0.8, 0.9, 11.5, 0.5, "GROUP A  |  SOUTH REGION INTERNSHIP  |  17 DECEMBER 2026", 14, True, RGBColor(0xF2,0xC9,0x7D))
box(s, 0.8, 1.5, 11.8, 1.8, "Inclusive UHC and digital access: maternal and newborn care navigation in rural Raichur, Karnataka", 36, True, RGBColor(255,255,255))
box(s, 0.8, 3.7, 11.5, 1.2, "How can a woman move from recognising a pregnancy or newborn need to care, benefits, completed referrals and follow-up - even with little digital access?", 18, False, RGBColor(0xDC,0xEB,0xE3))
box(s, 0.8, 5.2, 11.5, 1.2, ["Benefits compared: JSSK (free delivery and newborn care) and JSY (cash for institutional delivery) in Karnataka, Kerala and Tamil Nadu", "Team: Sathyanarayana V (leader, unavailable) | Kevin Joseph (interim coordinator) | Athul Krishna V K (prototype)"], 14, False, RGBColor(255,255,255))
notes(s, "Setting is provisional pending supervisor confirmation (district values from NFHS-5 transcription, source S02). Repository: https://github.com/somebeing2/uhc (branch kevin-project).")

# 2 Pathway
s = prs.slides.add_slide(BLANK)
header(s, "Seven steps, and a person helps at every one", "The pathway")
s.shapes.add_picture(str(ROOT / "docs" / "journey_map.png"), Inches(0.6), Inches(1.65), width=Inches(8.4))
box(s, 9.3, 1.75, 3.5, 4.9, ["Karnataka: no online JSY/JSSK application or tracker located - ASHA and the nearest health centre are the official route (S08).", "Tamil Nadu: PICME online self-registration for RCH ID, plus helpdesk (S11).", "Kerala: DISHA 1056 helpline; Mathruyanam free ride home (S17, S15).", "108 emergency ambulance verified in all three states."], 14, False, DARK, fill=LIGHT)
footer(s, "Source: data/pathway.csv; docs/journey_map.md. The prototype never diagnoses or chooses a facility.", 2)
notes(s, "Sources: S08 yuvakanaja.karnataka.gov.in; S11 picme3.tn.gov.in; S15/S16 health.kerala.gov.in; S17 disha1056.com; S09 nhm.tn.gov.in.")

# 3 Evidence
s = prs.slides.add_slide(BLANK)
header(s, "High state coverage, but Raichur and early care lag", "What the evidence shows")
for i, (num, lab) in enumerate([("77.3%", "rural Karnataka mothers with a first-trimester check-up (NFHS-6)"), ("88.9%", "institutional births in Raichur vs 97.0% state (NFHS-5)*"), ("Rs 6,277", "average out-of-pocket spend per public-facility delivery, Raichur (NFHS-5)*")]):
    box(s, 0.6 + i * 4.15, 1.8, 3.9, 1.0, num, 40, True, GREEN)
    box(s, 0.6 + i * 4.15, 2.8, 3.9, 0.9, lab, 13, False, MUTED)
rows = [["Indicator", "Karnataka rural (NFHS-6, 2023-24)", "Raichur (NFHS-5, 2019-20)*"],
        ["4+ antenatal visits", "81.9%", "67.5%"],
        ["Mother postnatal care within 2 days", "93.2%", "76.1%"],
        ["Births in public facility", "68.4%", "64.4%"],
        ["Household health insurance", "68.1%", "17.8%"]]
table(s, 0.6, 4.0, 12.1, rows, [4.5, 3.8, 3.8], 13, 0.45)
footer(s, "Sources: S01 NFHS-6 State Fact Sheets (Verified). *S02 Raichur values from a transcription of NFHS-5 district fact sheets - needs confirmation.", 3)
notes(s, "Raichur is among the four weakest of 30 Karnataka districts on institutional births, early PNC, OOP and insurance in NFHS-5 (S02). NFHS-6: https://www.nfhsiips.in/ (S01).")

# 4 Comparison
s = prs.slides.add_slide(BLANK)
header(s, "Same national design; state detail and tracking differ", "JSSK and JSY in three states")
rows = [["", "Karnataka", "Kerala", "Tamil Nadu"],
        ["JSSK - what you get", "Free delivery incl. caesarean, medicines, tests; meals 2/7 days; free ride home (Nagu Magu)", "Free care incl. caesarean; meals 3/7 days; OP fee waiver; care to 42 days; newborns to 30 days*", "Free delivery, caesarean, medicines, tests, blood, diet, transport; JSSK-102 drop-back"],
        ["JSY - amount", "Rs 700 rural / 600 urban; Rs 500 home (BPL, SC/ST)", "Rs 700 / 600 / 500; BPL aged 19+* and SC/ST", "Rs 700 rural / 600 urban"],
        ["State top-up (context)", "Madilu 19-item kit", "Mathruyanam transport", "Dr. Muthulakshmi Reddy scheme: Rs 18,000 (first pregnancy)"],
        ["Online route", "Not located", "DISHA 1056 (phone)", "PICME registration"],
        ["Payment / grievance tracking", "Not located", "Not located", "Not located (JSY payment)"]]
table(s, 0.6, 1.7, 12.1, rows, [2.5, 3.2, 3.2, 3.2], 12, 0.8)
footer(s, "Sources: S04, S06, S08, S10, S13-S15, S17. *Conflicts with national rule - needs confirmation. Full 11-field table: data/benefit_comparison.csv.", 4)
notes(s, "JSY HPS rule (S06, Lok Sabha USQ 5595, 4 Apr 2025). Kerala JSSK (S13, 14 Jun 2025). TN MRMBS (S10, TN HFW Performance Budget).")

# 5 Prototype
s = prs.slides.add_slide(BLANK)
header(s, "A safe, source-linked navigator that works offline-first", "The prototype")
box(s, 0.6, 1.75, 6.2, 4.9, ["10 navigation records, each with sources, status and date", "JSSK/JSY comparison: 2 benefits x 3 states x 11 identical fields", "Help routes: in-person and phone first for users without a smartphone", "Safety: never diagnoses or picks a hospital; clinical questions show a boundary message; referral checklist only after a clinician advises", "Synthetic facilities removed from the app; only facility types shown", "19 automated tests pass (data, logic, headless app)"], 17, False, DARK, fill=LIGHT)
rows = [["Synthetic test", "Result"], ["T1 KA first pregnancy: registration + ANC", "PASS (after 1 fix)"], ["T2 KA high-risk referral advised", "PASS - boundary shown"], ["T3 Kerala: what JSSK covers", "PASS"], ["T4 TN: registration / tracking", "PASS - PICME shown"], ["T5 KA: no smartphone", "PASS - offline routes"]]
table(s, 7.1, 1.75, 5.6, rows, [3.6, 2.0], 13, 0.55)
box(s, 7.1, 5.3, 5.6, 1.2, "Synthetic walkthroughs by the team against the prototype - not user research.", 12, False, RED)
footer(s, "Run: streamlit run app.py | Tests: python -m pytest -q | Log: research/testing_log.md", 5)
notes(s, "T1 initially failed (antenatal record not returned for 'register pregnancy'); a search synonym was added and all five passed on re-run.")

# 6 Recommendations
s = prs.slides.add_slide(BLANK)
header(s, "Fix the joins between steps, and confirm the evidence first", "Failure points and recommendations")
rows = [["Failure point", "Recommendation"],
        ["F1 Late registration", "ASHA early outreach; consider Karnataka self-registration with ASHA back-up (like PICME)"],
        ["F2 Referral not completed", "Staff write destination and date; feedback to referring PHC; high-risk call follow-up"],
        ["F3 Spending despite JSSK", "Show entitlements and a grievance route in Kannada at facilities"],
        ["F4 JSY papers and payment unclear", "One current rule sheet; payment status via ASHA or SMS"],
        ["F5 Postnatal follow-up missed", "Discharge-to-ASHA handover list and reminder calls"]]
table(s, 0.6, 1.7, 7.6, rows, [2.8, 4.8], 12, 0.62)
box(s, 8.5, 1.7, 4.2, 4.9, ["For supervisor confirmation:", "1. Raichur as the setting (district data need official check)", "2. JSSK + JSY as the two benefits", "3. Conflicting rules: JSSK BPL card (KA), JSY age 19+ (KL), newborn age limit (KL)", "4. Leader's workstream completed by interim coordinator - review on his return", "5. Approval route before any real-user testing"], 14, False, DARK, fill=RGBColor(0xFF,0xF3,0xD6))
footer(s, "Evidence: research/evidence_matrix.csv, information_gaps.csv, decision_log.csv.", 6)
notes(s, "Failure points are evidence-informed hypotheses, not user findings. See docs/failure_points.md.")

out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "presentation"
out.mkdir(parents=True, exist_ok=True)
prs.save(out / "Group_A_Presentation.pptx"); print("saved", out / "Group_A_Presentation.pptx")
