"""Build the six-slide group presentation and speaker notes.
Usage: python scripts/build_slides.py [output_dir] [app_screenshot.png]
Content follows report/report_source.md and research/verification_update.md."""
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
    text(s, 24.5, 0.75, 8.8, 1.4, [presenter + "  |  29 Dec 2026"], size=12, color=RGBColor(0xFF, 0xF3, 0xD6))
    text(s, 1.2, 18.0, 31, 0.9, ["Group A | Inclusive UHC and Digital Access | South Region Internship | Sources S01–S51 and public review A01–A13"], size=9, color=GREY)
    s.notes_slide.notes_text_frame.text = notes
    return s

def table(s, x, y, w, rows, colw, size=11):
    t = s.shapes.add_table(len(rows), len(rows[0]), Cm(x), Cm(y), Cm(w), Cm(0.8 * len(rows))).table
    for j, cw in enumerate(colw): t.columns[j].width = Cm(cw)
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            c = t.cell(i, j); c.text = str(v)
            c.fill.solid()
            c.fill.fore_color.rgb = GREEN if i == 0 else (RGBColor(0xe5, 0xf2, 0xee) if i % 2 else RGBColor(0xf5, 0xf9, 0xf8))
            for p in c.text_frame.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(size)
                    run.font.bold = (i == 0)
                    run.font.color.rgb = RGBColor(255, 255, 255) if i == 0 else DARK
    return t

# 1 Question and scope
s = slide("Diabetes follow-up in Karnataka", "Group A",
          "Start with the question a patient may have after a home visit. Where do I go next, what do I bring and who can help if I have no smartphone?")
text(s, 1.2, 3.5, 31, 3.6, ["**What happens after a diabetes screening at home?**",
     "We followed the route to primary care, hospital cover and return after discharge."], size=21)
table(s, 1.2, 7.8, 31, [["State", "Hospital cover", "Community care"],
                        ["Karnataka", "AB-ArK", "Gruha Arogya"],
                        ["Kerala", "KASP", "Amrutham Arogyam"],
                        ["Tamil Nadu", "CMCHIS", "Makkalai Thedi Maruthuvam"]], [7, 10, 14], size=15)
text(s, 1.2, 13.3, 30.5, 3.4, ["**Six cases across three states**",
     "The comparison covers 15 criteria, including eligibility, documents, application channels, assistance and complaints."], size=16)

# 2 Pathway today
s = slide("Where follow-up can break down", "Group A",
          "Distinguish the NFHS indicator from diagnosed diabetes prevalence. Ask who gives a patient the next appointment and how the hospital hands care back to the primary care team.")
def pathway_image(s, name, summary):
    path = ROOT / "docs/maps" / name
    if path.is_file():
        from PIL import Image
        with Image.open(path) as pic:
            height = min(14.7, 9.6 * pic.height / pic.width)
        s.shapes.add_picture(str(path), Cm(1.2), Cm(2.9), height=Cm(height))
    else:
        text(s, 1.2, 3.5, 9.4, 13, summary, size=15)
pathway_image(s, "fig8_KA_diabetes_pathway_current.png", ["**The seven steps**", "1. Home screening", "2. Recording and diagnosis", "3. Medicines", "4. Follow-up", "5. Referral", "6. Hospital treatment", "7. Return to primary care"])
text(s, 11.5, 3.3, 21, 14, ["**Burden (NFHS-6, S46):** high blood sugar or on medicine - Karnataka women 22.3%, men 26.1% (NFHS-5: 14.0%, 15.6%).",
     "**Scale:** 2,44,53,431 diabetes screenings and 19,76,704 diagnoses on Karnataka's NCD portal in 2024-25 (S06).",
     "**Documented:** household screening, free medicines at the AAM, referral to 31 district / 347 CHC NCD clinics, AB-ArK hospital cover up to Rs 5 lakh per eligible family (S06, S02).",
     "**Local details to verify:** follow-up interval, refill rule, referral criteria; the link from the hospital episode back to the AAM (S08, S45; not found).",
     "**Digital access.** The national Ayushman card portal describes self-service. State ArKID tracking remains unconfirmed (A04)."], size=15)

# 3 Comparison
s = slide("What can someone check online?", "Group A",
          "The 17 December comparison retains its original classifications. The 29 December review distinguishes instructions from transactions. No ID or patient data was entered.")
table(s, 1.2, 3.2, 31, [["", "Karnataka", "Kerala", "Tamil Nadu"],
                        ["Hospitalisation assurance", "AB-ArK: Aadhaar + PDS card at counter; state lookup unconfirmed", "KASP: kiosk in hospital; check current enrolment", "CMCHIS: VAO income certificate, ration card, Aadhaar; 6 tiles untested"],
                        ["Community NCD programme", "Gruha Arogya home visits (A01, A02)", "Amrutham Arogyam: 30+, free medicines incl. insulin to PHC", "MTM: screening and doorstep medicines for eligible patients"]], [6.5, 8.2, 8.2, 8.1], size=12)
text(s, 1.2, 9.6, 31, 8, ["**Tamil Nadu.** CMCHIS describes how to look up family members and remaining cover (A11).",
     "**Kerala.** eHealth describes appointments at participating facilities. Verify the service locally (A08).",
     "**Karnataka.** Government reports describe household screening. The state refill schedule remains unclear (A01–A03).",
     "**Scope.** No signed-in transaction was tested. Facility totals vary by reporting date and definition.",
     "The original 90 cells include 62 with official evidence, 16 with secondary evidence, four unverified, three with no finding and five with conflicting sources."], size=15)

# 4 Failure points -> proposed pathway
s = slide("Five prioritised improvements", "Group A",
          "Start with the rules, then connect referrals to discharge. A paper slip and in-person support make the next step clear without a smartphone. These are proposals for review.")
pathway_image(s, "fig9_KA_diabetes_pathway_proposed.png", ["**Proposed handover**", "Record the next date.", "Give the patient a copy.", "Link each referral to the discharge record.", "Offer help in person or by phone."])
table(s, 11.2, 3.2, 21.5, [["#", "Improvement", "Responsible institution"],
                           ["1", "Publish Gruha Arogya order, handbook and follow-up rules", "Health & FW Dept, Karnataka; NHM NCD cell"],
                           ["2", "One patient identifier from screening to referral and discharge", "Health & FW Dept, Karnataka with SAST"],
                           ["3", "Patient-held screening and follow-up slip (print / SMS)", "NHM Karnataka; ASHAs and CHOs"],
                           ["4", "Assisted-first follow-up: ASHA, AAM, 104 helpline", "NHM Karnataka; AAM teams"],
                           ["5", "Citizen view of ArKID and cover; grievance receipt and time limit", "SAST; Praja Seve iPGRS"]], [1.2, 11.3, 9], size=12)

# 5 Prototype
s = slide("Prototype: a source-linked navigator", "Group A",
          "Demonstrate Find help using the synthetic query free diabetes medicines, then show the response to a clinical question. Use fictional examples only.")
if SHOT and SHOT.exists():
    s.shapes.add_picture(str(SHOT), Cm(1.2), Cm(3.0), width=Cm(16.5))
else:
    text(s, 1.2, 3.5, 15.7, 13.5, ["**Try the prototype**", "Select Karnataka in Find help.", "Search for free diabetes medicines.", "Read the evidence and next step.", "Check the assisted routes under Get help."], size=18)
text(s, 18.4, 3.2, 14.5, 14, ["**8 records:** DF-01 to DF-06 (verified data feed) plus 2 Karnataka pathway records; every record shows sources and what is not confirmed.",
     "**Pages:** find help, current and proposed journey, referral checklist, six-case comparison, offline-first help routes, NFHS-6 indicators, sources.",
     "**Safety:** no diagnosis, readings, doses or hospital choice; 108 for emergencies.",
     "**Data template** for new records (data/data_template.csv).",
     "**Testing.** Automated checks and six synthetic walkthroughs are documented in the repository. No real users participated."], size=14)

# 6 Recommendations and next steps
s = slide("What we recommend and what happens next", "Group A",
          "Close with the practical actions and explain what still requires confirmation. Describe AI assistance and manual verification separately from any future field testing.")
text(s, 1.2, 3.3, 15.5, 14, ["**Three actions within reach**", "1. Publish the Gruha Arogya rules (I1; R1, R6).", "2. Link the community record and the AB-ArK episode with one identifier (I3; R7).",
     "3. Test the online services with permission before claiming they work (R10).",
     "**For review**", "Confirm the two benefit types, the text of G.O. 560 and approval requirements for any future user study."], size=15)
text(s, 17.5, 3.3, 15.3, 14, ["**AI assistance and manual verification**",
     "We used ChatGPT to cross-check the report, source references, data tables and prototype test results. The work was also checked manually. AI tools assisted with drafting, coding and testing. The team takes responsibility for the final content and conclusions.",
     "**Evidence limits**", "No patient interviews, facility visits or signed-in portal transactions were conducted."], size=15)

OUT.mkdir(parents=True, exist_ok=True)
prs.save(OUT / "Group_A_Presentation.pptx"); print(OUT / "Group_A_Presentation.pptx", len(prs.slides))

# Text outline of the deck for git (the PPTX is a binary output)
ROOT = pathlib.Path(__file__).resolve().parents[1]
md = ["# Group A - six-slide presentation (text outline)", "", "Generated from Group_A_Presentation.pptx by scripts/build_slides.py. Speaker notes are included under each slide.", ""]
for i, sl in enumerate(prs.slides, 1):
    texts = [sh.text_frame.text for sh in sl.shapes if sh.has_text_frame and sh.text_frame.text.strip()]
    md.extend([f"## Slide {i} - {texts[0] if texts else ''}", ""])
    for t in texts[1:]:
        md += ["- " + x.strip() for x in t.splitlines() if x.strip()]
    for sh in sl.shapes:
        if sh.has_table:
            for r in sh.table.rows: md.append("- " + " | ".join(c.text for c in r.cells))
    if sl.has_notes_slide: md += ["", "Speaker notes: " + sl.notes_slide.notes_text_frame.text.strip()]
    md.append("")
(ROOT / "presentation" / "Group_A_Presentation.md").write_text("\n".join(md), encoding="utf-8")
