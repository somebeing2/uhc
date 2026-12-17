"""Writes research/decision_log.csv, information_gaps.csv, contribution_record.csv and benefit_comparison_wide.csv.
The decision log keeps the retired maternal-pathway decisions (DEC01-DEC11) marked as superseded, for transparency."""
import csv, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
R = ROOT / "research"
def write(name, h, rows):
    with open(R / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(h); w.writerows(rows)
    print(name, len(rows))

# ---- decision log ----
old = list(csv.reader(open(R / "decision_log.csv", encoding="utf-8")))
H = old[0]
rows = []
for r in old[1:]:
    if r[0] in [f"DEC{i:02d}" for i in range(1, 12)]:
        r = r[:]; r[H.index("status")] = "Superseded by DEC12 (17 Dec 2026)"; r[H.index("made_by")] = "AI assistant (Grok Bot) on Kevin Joseph's behalf (originally logged as Kevin Joseph)"; rows.append(r)
NEW = [
 ["DEC12","2026-12-17","Retire the maternal and newborn pathway (Raichur; JSSK and JSY) and rebuild the group package on the Karnataka diabetes follow-up pathway",
  "Keep maternal pathway; switch to diabetes follow-up",
  "The task sheet (Individual Work row 5) names 'diabetes follow-up' as the example pathway for the group; Kevin Joseph's accepted individual topic (row 6, 'No Revision, topic accepted') already compares AB-ArK, KASP, CMCHIS, Gruha Arogya, Amrutham Arogyam and MTM and traces the Karnataka diabetes pathway with 155 evidence rows from 45 sources. One evidence base for the individual and group outputs avoids two competing comparisons. Maternal content stays in git history only.",
  "Task sheet 3999878; Comparison_Matrix_v1.0","Proposed by the AI assistant (Grok Bot) on Kevin Joseph's behalf after the 17 Dec 2026 gap analysis; Kevin to confirm","Confirmed","Yes - supervisor to note at the 18 Dec review"],
 ["DEC13","2026-12-17","Defined Karnataka setting: public primary care through Ayushman Arogya Mandirs with Gruha Arogya household screening, as piloted in Kolar and extended statewide",
  "A single district with district data; the state programme setting","The pathway is defined by the programme design, which is statewide; no district-level NCD data were used, so the setting is the programme route rather than a district. Kolar is named as the pilot district in official and media sources.",
  "S30; S08","AI assistant (Grok Bot) on Kevin Joseph's behalf","Proposed - Kevin to confirm","Yes"],
 ["DEC14","2026-12-17","Two benefits = two benefit types (hospitalisation assurance; community NCD programme), one scheme per state, giving six cases",
  "Same national scheme in three states; two benefit types","Both benefit types meet in the diabetes pathway (screening and medicines in the community, complications in hospital). Like-for-like limits are recorded in the Comparability sheet.","Report 2.3; Comparability sheet","AI assistant (Grok Bot) on Kevin Joseph's behalf","Proposed - Kevin to confirm","Yes - one-line confirmation that this reading of 'two selected health benefits' is acceptable"],
 ["DEC15","2026-12-17","One merged source register: keep S01-S45 IDs from the individual register; add S46-S51 for group-only sources","Renumber; keep two registers","Keeps every individual citation valid in the group brief and the prototype.","research/source_register.csv","AI assistant (Grok Bot) on Kevin Joseph's behalf","Proposed - Kevin to confirm","No"],
 ["DEC16","2026-12-17","Prototype records = DF-01 to DF-06 plus two pathway records (NR-07, NR-08)","Keep 10 maternal records; feed only","Uses the verified feed; 8 records sit inside the 6-10 range in the task sheet.","research/data_feed.csv","AI assistant (Grok Bot) on Kevin Joseph's behalf","Proposed - Kevin to confirm","No"],
 ["DEC17","2026-12-17","Leader-row content (assessment, current and proposed maps, five improvements) prepared by Kevin Joseph as interim coordinator, inside the brief and as a standalone note","Leave blank until the leader returns","Group package needs the pathway analysis; the note says clearly who prepared it and that the leader should review it.","Task sheet row 5","AI assistant (Grok Bot) on Kevin Joseph's behalf","Proposed - Kevin to confirm","Yes - whether it counts towards the leader's individual output is for the supervisor"],
 ["DEC18","2026-12-17","AI assistance disclosed in every output; claims audit author column left for Kevin to initial","-","Integrity requirement (Schedule row 25: 'Verify facts and substantive AI assistance').","Task sheet Schedule row 25","AI assistant (Grok Bot) on Kevin Joseph's behalf","Proposed - Kevin to confirm","No"],
]
write("decision_log.csv", H, rows + NEW)

# ---- information gaps (from the verification items still open + group gaps) ----
vr = list(csv.DictReader(open(R / "verification_required.csv", encoding="utf-8")))
GH = ["gap_id","case_or_area","description","status","what_would_resolve","owner","priority"]
G = []
for v in vr:
    out = v.get("Outcome (17 December 2026)", "")
    if "Closed as a Conflict" in v.get("Outcome (4 December 2026)", "") and "figure updated" in out:
        st = "Open (conflict shown)"
    else:
        st = "Open"
    G.append([f"G{len(G)+1:02d}", f"{v['Case ID']} {v['Criterion']}", v["Item as recorded"], st, v["What would resolve it"], "Kevin Joseph", v["Priority"]])
G += [
 [f"G{len(G)+1:02d}","TN-A C03","G.O.(Ms) No. 560 order text (Tamil scan) not read; income limit rests on the listing title and S15","Needs confirmation","Manual read of the order PDF","Kevin Joseph","Medium"],
 [f"G{len(G)+2:02d}","Pathway P4","Gruha Arogya follow-up interval, refill rule and referral criteria not published","Not found","Health Department order or handbook (R1, R6)","Supervisor / Health Department","High"],
 [f"G{len(G)+3:02d}","Prototype","No testing with real users","Open","Supervisor and, if needed, ethics approval before any user testing","Supervisor","Medium"],
 [f"G{len(G)+4:02d}","Cover pages","Internship period and supervisor name not stated in any file received","Open","Kevin to fill the highlighted fields","Kevin Joseph","High"],
]
write("information_gaps.csv", GH, G)

# ---- contribution record ----
CH = ["member","assigned_role","task_sheet_assignment","actual_contribution","evidence","dates","review_status","notes"]
C = [
 ["Kevin Joseph","Member; interim project coordinator while the leader was unavailable","Individual Work row 6: Digital access to health benefits - six-case comparison matrix; workflow maps; recommendations",
  "Set the brief, chose the schemes and comparison criteria, supplied corrections and decides what is submitted (per his internal work log). Took on coordination of Group A while the leader was unavailable and directed the AI assistant to complete the group package.",
  "Comparison_Matrix and Report (individual folder); instructions given in the work sessions of 3-4 and 15-17 Dec 2026","3 Dec - 17 Dec 2026","Self-reported; for supervisor review",
  "Kevin is responsible for checking and submitting all work below that the AI assistant produced on his behalf."],
 ["AI assistant (Grok Bot), working on Kevin Joseph's instructions","Tool used by Kevin Joseph","-",
  "Individual: drafted the six-case comparison matrix (155 evidence rows, 90 cells, 45 sources), the 35-page report with 8 workflow maps, recommendations R1-R10, data feed DF-01 to DF-06 and claims audit (3-4 Dec 2026); rechecked sources and prefilled the claims audit (17 Dec 2026). Group: merged source register; current and proposed journey maps; five ranked improvements; consolidated brief; slides; prototype restructuring (data, modules, tests); ran the synthetic tests; handover note and manifest.",
  "Commits on branch kevin-project; internal work log","3-4 Dec and 15-17 Dec 2026","For Kevin Joseph to review",
  "Disclosed as substantial AI assistance (Schedule row 25). Facts trace to the source register; nothing was tested with real users."],
 ["Sathyanarayana V","Assigned team leader","Individual Work row 5: UHC service access and continuity - 3-4-page assessment; current and proposed journey maps; five prioritised improvements",
  "No contribution recorded in the repository or in the files received during this work; he was unavailable.","None","-","Pending his review",
  "The pathway assessment, maps and improvements in this package were drafted by the AI assistant on Kevin Joseph's behalf as interim coordinator and are not attributed to Sathyanarayana. He should review them when available; the supervisor decides how this affects individual credit."],
 ["Athul Krishna V K","Prototype lead","Individual Work row 7: Health-service navigation prototype - working prototype with 6-10 records; test log; data template; short technical handover note",
  "Authored the starter Streamlit app (app.py page structure and styling), starter data CSVs, empty module files and research/evidence_brief.md (initial commit 16f1392).","Initial commit 16f1392","16 Dec 2026","Pending his review",
  "His starter UI and styling are kept. Data, logic, tests, records and the data template were rebuilt for the diabetes pathway by the AI assistant on Kevin Joseph's behalf; Athul should review the restructured app before the 23 Dec submission."],
]
write("contribution_record.csv", CH, C)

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
