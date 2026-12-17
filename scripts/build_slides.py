"""Builds the six-slide group presentation (Group_A_Presentation.pptx) with a presenter slot for each member.
Usage: python scripts/build_slides.py [output_dir] [app_screenshot.png]
Prepared by the AI assistant (Grok Bot) on Kevin Joseph's behalf; text is drawn from report/report_source.md."""
import pathlib, sys
from pptx import Presentation
from pptx.util import Cm, Pt
from pptx.dml.color import RGBColor
ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "presentation"
SHOT = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else None
GREEN, DARK, GREY, AMBER = RGBColor(0x18, 0x3B, 0x35), RGBColor(0x22, 0x22, 0x22), RGBColor(0x55, 0x60, 0x5C), RGBColor(0xB7, 0x79, 0x1F)
prs = Presentation(); prs.slide_width, prs.slide_height = Cm(33.867), Cm(19.05)
BL = prs.slide_layouts[6]

def text(s, x, y, w, h, lines, size=16, color=DARK, bold_first=False):
    import re as _re
    tb = s.shapes.add_textbox(Cm(x), Cm(y), Cm(w), Cm(h)); tf = tb.text_frame; tf.word_wrap = True
    for i, l in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        for part in _re.split(r"(\*\*.+?\*\*)", l):
            if not part: continue
            r = p.add_run(); b = part.startswith("**"); r.text = part.strip("*") if b else part
            r.font.size = Pt(size); r.font.color.rgb = color; r.font.bold = b or (bold_first and i == 0)
        p.space_after = Pt(6)
    return tb

def slide(title, presenter, notes):
    s = prs.slides.add_slide(BL)
    bar = s.shapes.add_shape(1, 0, 0, prs.slide_width, Cm(2.6)); bar.fill.solid(); bar.fill.fore_color.rgb = GREEN; bar.line.fill.background()
    text(s, 1.2, 0.5, 23, 1.8, [title], size=22, color=RGBColor(255, 255, 255), bold_first=True)
    text(s, 24.5, 0.75, 8.8, 1.4, ["Presenter: " + presenter], size=12, color=RGBColor(0xFF, 0xF3, 0xD6))
    text(s, 1.2, 18.0, 31, 0.9, ["Group A | Inclusive UHC and Digital Access | South Region Internship | Sources: merged register S01-S51 (research/source_register.csv)"], size=9, color=GREY)
    s.notes_slide.notes_text_frame.text = notes
    return s

def table(s, x, y, w, rows, colw, size=11):
    t = s.shapes.add_table(len(rows), len(rows[0]), Cm(x), Cm(y), Cm(w), Cm(0.8 * len(rows))).table
    for j, cw in enumerate(colw): t.columns[j].width = Cm(cw)
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            c = t.cell(i, j); c.text = str(v)
            for p in c.text_frame.paragraphs:
                for run in p.runs: run.font.size = Pt(size); run.font.bold = (i == 0)
    return t

# 1 Title and team slots
s = slide("Diabetes follow-up and health benefits in Karnataka", "Kevin Joseph (interim coordinator)",
          "Introduce the question and the team. Explain that the leader, Sathyanarayana V, was unavailable, and that the pathway slides were prepared on the interim coordinator's behalf with AI assistance. Each member presents their own part.")
text(s, 1.2, 3.3, 31, 3.2, ["**Question: how does a person in Karnataka move from screening for diabetes to care, benefits, referral and follow-up, including when digital access is difficult?**",
     "Pathway: diabetes follow-up in public primary care (Ayushman Arogya Mandirs, Gruha Arogya screening). Comparisons: Kerala and Tamil Nadu."], size=17)
table(s, 1.2, 7.4, 31, [["Member", "Role", "Presents", "Contribution (see contribution record)"],
                        ["Sathyanarayana V", "Assigned team leader (unavailable)", "Slides 2 and 4 if available; otherwise Kevin Joseph", "Pathway assessment not authored by him; to review"],
                        ["Kevin Joseph", "Member; interim coordinator", "Slides 1, 3 and 6", "Individual six-case comparison; directed the group package (prepared with AI assistance)"],
                        ["Athul Krishna V K", "Prototype lead", "Slide 5", "Starter app and UI; to review the rebuilt prototype"]], [5.5, 7, 8.5, 10], size=12)
text(s, 1.2, 12.6, 31, 4.5, ["Internship period: [Internship period - Kevin to fill]    Supervisor: [Supervisor name - Kevin to fill]",
     "Disclosure: the package was prepared with substantial AI assistance (Grok Bot) on Kevin Joseph's instructions; facts trace to the source register; no real-user testing."], size=13, color=AMBER)

# 2 Pathway today
s = slide("The pathway today: gaps in the middle", "Sathyanarayana V (if available) / Kevin Joseph",
          "Walk through the seven steps. Stress that follow-up rules are not published and that no source describes how the hospital informs the AAM. Burden: NFHS-6 22.3% of women and 26.1% of men 15+ in Karnataka have high blood sugar or take medicine (S46).")
s.shapes.add_picture(str(ROOT / "docs/maps/fig8_KA_diabetes_pathway_current.png"), Cm(1.2), Cm(2.9), height=Cm(14.9))
text(s, 11.5, 3.3, 21, 14, ["**Burden (NFHS-6, S46):** high blood sugar or on medicine - Karnataka women 22.3%, men 26.1% (NFHS-5: 14.0%, 15.6%).",
     "**Scale:** 2,44,53,431 diabetes screenings and 19,76,704 diagnoses on Karnataka's NCD portal in 2024-25 (S06).",
     "**Documented:** household screening, free medicines at the AAM, referral to 31 district / 347 CHC NCD clinics, AB-ArK hospital cover up to Rs 5 lakh per family (S06, S02).",
     "**Not published:** follow-up interval, refill rule, referral criteria; the link from the hospital episode back to the AAM (S08, S45; not found).",
     "**Citizen digital access:** none until the ArKID card at hospital; no status view (S01; not found)."], size=15)

# 3 Comparison
s = slide("Six cases: citizens can read, not transact", "Kevin Joseph",
          "Kevin's individual output. Two benefit types x three states. 155 evidence rows, 45 sources (3-4 Dec, rechecked 17 Dec 2026). Mention the five-status taxonomy and that conflicts are shown, not resolved.")
table(s, 1.2, 3.2, 31, [["", "Karnataka", "Kerala", "Tamil Nadu"],
                        ["Hospitalisation assurance", "AB-ArK: Aadhaar + PDS card at counter; hospital login only", "KASP: kiosk in hospital; new registration not open", "CMCHIS: VAO income certificate, ration card, Aadhaar; 6 tiles untested"],
                        ["Community NCD programme", "Gruha Arogya: rules only in news/social post; no order found", "Amrutham Arogyam: 30+, free medicines incl. insulin to PHC", "MTM: 18+ screening; doorstep medicines 45+; staff portal"]], [6.5, 8.2, 8.2, 8.1], size=12)
text(s, 1.2, 9.6, 31, 8, ["**F1** No case offers a verified online route to enrol, check status or see a record.",
     "**F2** Community programmes are digital on the staff side only (NCD portal, Shaili app, MTM portal).",
     "**F3** Document burden sits with hospital schemes; heaviest for CMCHIS.   **F5** Only NHM Tamil Nadu publishes grievance time limits.",
     "**F7** Figures conflict: CMCHIS hospitals 2,168 vs 1,700; KASP 547 vs 597 (rechecked 17 Dec 2026).",
     "Matrix cells: 62 official, 16 secondary, 4 unverified, 3 not found, 5 conflict (90)."], size=15)

# 4 Failure points -> proposed pathway
s = slide("Five prioritised improvements", "Sathyanarayana V (if available) / Kevin Joseph",
          "Present the proposed pathway and the ranking logic: I1 first because everything else needs published rules; I3 is the smallest change that makes continuity visible; I2 and I4 serve people with limited digital access. All effects are hypotheses.")
s.shapes.add_picture(str(ROOT / "docs/maps/fig9_KA_diabetes_pathway_proposed.png"), Cm(1.2), Cm(2.9), height=Cm(14.9))
table(s, 11.2, 3.2, 21.5, [["#", "Improvement", "Responsible institution"],
                           ["1", "Publish Gruha Arogya order, handbook and follow-up rules", "Health & FW Dept, Karnataka; NHM NCD cell"],
                           ["2", "One patient identifier from screening to referral and discharge", "Health & FW Dept, Karnataka with SAST"],
                           ["3", "Patient-held screening and follow-up slip (print / SMS)", "NHM Karnataka; ASHAs and CHOs"],
                           ["4", "Assisted-first follow-up: ASHA, AAM, 104 helpline", "NHM Karnataka; AAM teams"],
                           ["5", "Citizen view of ArKID and cover; grievance receipt and time limit", "SAST; Praja Seve iPGRS"]], [1.2, 11.3, 9], size=12)

# 5 Prototype
s = slide("Prototype: a source-linked navigator", "Athul Krishna V K",
          "Athul presents the tool he started; the data, modules and tests were rebuilt for the diabetes pathway on Kevin Joseph's behalf. Demonstrate Find help with 'free diabetes medicines' and a clinical question to show the boundary message.")
if SHOT and SHOT.exists():
    s.shapes.add_picture(str(SHOT), Cm(1.2), Cm(3.0), width=Cm(16.5))
text(s, 18.4, 3.2, 14.5, 14, ["**8 records:** DF-01 to DF-06 (verified data feed) plus 2 Karnataka pathway records; every record shows sources and what is not confirmed.",
     "**Pages:** find help, current and proposed journey, referral checklist, six-case comparison, offline-first help routes, NFHS-6 indicators, sources.",
     "**Safety:** no diagnosis, readings, doses or hospital choice; 108 for emergencies.",
     "**Data template** for new records (data/data_template.csv).",
     "**Tests (17 Dec 2026, run by the AI assistant):** 20/20 automated tests passed; 6/6 synthetic walkthroughs passed. No real users."], size=14)

# 6 Recommendations and next steps
s = slide("What we recommend and what happens next", "Kevin Joseph",
          "Close with the three most feasible actions, the open verifications for the supervisor, and the contribution statement. Mention that the leader and Athul have yet to review their entries.")
text(s, 1.2, 3.3, 15.5, 14, ["**Three actions within reach**", "1. Publish the Gruha Arogya rules (I1; R1, R6).", "2. Link the community record and the AB-ArK episode with one identifier (I3; R7).",
     "3. A supervised, logged-in test of the online tiles before the tool claims they work (R10).",
     "**Needs supervisor confirmation**", "Reading of 'two selected benefits' as two benefit types; leader-row content drafted for an absent leader; CMCHIS helpline-hours conflict; G.O. 560 text; any real-user testing."], size=15)
text(s, 17.5, 3.3, 15.3, 14, ["**Contributions**", "Kevin Joseph: individual comparison (prepared with AI assistance); directed the group package as interim coordinator.",
     "Athul Krishna V K: starter prototype and UI.", "Sathyanarayana V: unavailable; to review the pathway material.",
     "AI assistant (Grok Bot): drafting, source checks, code and test runs on Kevin's instructions.",
     "**Package:** 18-page brief, 4-page pathway assessment, this deck, prototype, source register (51), contribution record."], size=15)

OUT.mkdir(parents=True, exist_ok=True)
prs.save(OUT / "Group_A_Presentation.pptx"); print(OUT / "Group_A_Presentation.pptx", len(prs.slides))

# Text outline of the deck for git (the PPTX is a binary output)
ROOT = pathlib.Path(__file__).resolve().parents[1]
md = ["# Group A - six-slide presentation (text outline)", "", "Generated from Group_A_Presentation.pptx by scripts/build_slides.py. Speaker notes are included under each slide.", ""]
for i, sl in enumerate(prs.slides, 1):
    texts = [sh.text_frame.text for sh in sl.shapes if sh.has_text_frame and sh.text_frame.text.strip()]
    md.append(f"## Slide {i} - {texts[0] if texts else ''}")
    for t in texts[1:]:
        md += ["- " + x.strip() for x in t.splitlines() if x.strip()]
    for sh in sl.shapes:
        if sh.has_table:
            for r in sh.table.rows: md.append("- " + " | ".join(c.text for c in r.cells))
    if sl.has_notes_slide: md += ["", "Speaker notes: " + sl.notes_slide.notes_text_frame.text.strip()]
    md.append("")
(ROOT / "presentation" / "Group_A_Presentation.md").write_text("\n".join(md), encoding="utf-8")
