"""Writes research/evidence_matrix.csv, information_gaps.csv, decision_log.csv, contribution_record.csv
and research/benefit_comparison_wide.csv (rendered from data/benefit_comparison.csv)."""
import csv, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
R = ROOT/"research"
def write(name, h, rows):
    with open(R/name,"w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(h); w.writerows(rows)
    print(name, len(rows))
V,N,X="Verified","Needs confirmation","Not located"

EM_H=["evidence_id","pathway_stage","state_or_level","claim","evidence_type","finding_or_value","source_ids","verification_status","strength","implication_for_project"]
EM=[
["E01","J1-J2 Registration","Karnataka (rural)","First-trimester ANC check-up","Implementation","77.3% rural, 82.4% total (NFHS-6, 2023-24); 71.0% total in NFHS-5","S01",V,"Strong (survey)","Early contact still missed by about 1 in 4 rural mothers"],
["E02","J1-J2 Registration","Raichur district","First-trimester ANC check-up","Implementation","66.4% (NFHS-5, 2019-20)","S02",N,"Moderate (secondary transcription)","District lags state; justifies Raichur as setting"],
["E03","J2 Registration","Karnataka","MCP card among registered pregnancies","Implementation","97.6% (NFHS-6); Raichur 97.1% (NFHS-5)","S01;S02",V,"Strong","Card coverage is high; card is a stated benefit condition in KA"],
["E04","J3 ANC","Karnataka (rural)","At least 4 ANC visits","Implementation","81.9% rural / 84.5% total (NFHS-6); Raichur 67.5% (NFHS-5)","S01;S02",V,"Strong (state) / moderate (district)","Continuity of ANC is a failure point"],
["E05","J3 ANC","National","PMSMA free specialist ANC on 9th of each month","Programme design","Fixed-day assured ANC; Extended PMSMA for high-risk women with ASHA visits","S04",V,"Strong (official)","Navigation record R02/R03"],
["E06","J3 ANC","Tamil Nadu","PMSMA days","Programme design","9th and 24th of every month","S09",V,"Strong (official)","State variation in PMSMA frequency"],
["E07","J4 Referral","Tamil Nadu","High-risk monitoring","Programme design / implementation","State war room; 24x7 State/District/PHC call centres; >8.5 lakh mothers counselled (2025-26)","S09",V,"Moderate (state reported)","Model for assisted follow-up in KA"],
["E08","J4 Referral","Karnataka","Digital referral","Implementation","Online Referral System exists within state health assurance scheme (not maternity-specific)","S19",N,"Weak (title only)","No maternity referral tracking evidence located for KA"],
["E09","J5 Delivery","Karnataka (rural)","Institutional births / public facility share","Implementation","98.3% institutional, 68.4% in public facility (rural, NFHS-6)","S01",V,"Strong","JSSK relevance high in rural KA"],
["E10","J5 Delivery","Raichur district","Institutional births","Implementation","88.9% (NFHS-5) vs state 97.0%","S02;S01",N,"Moderate","Raichur had the 2nd-lowest institutional-birth share among 30 KA districts in NFHS-5 (transcribed data)"],
["E11","J5 Benefits","Karnataka","JSSK entitlements","Programme design","Free normal/caesarean delivery, medicines, lab tests, meals 2/7 days, drop-back vehicle","S08;S04",V,"Strong (official)","Record R04"],
["E12","J5 Benefits","Raichur / Karnataka","Out-of-pocket spend per public-facility delivery","Implementation","Raichur Rs 6,277; Karnataka Rs 4,954 (NFHS-5)","S02",N,"Moderate","Gap between free-care design and observed spending"],
["E13","J5 Benefits","National HPS","JSY rules","Programme design","Rs 700 rural / Rs 600 urban, BPL/SC/ST, govt or accredited private; Rs 500 home delivery (BPL)","S06",V,"Strong (parliamentary answer)","Applies to all three states (HPS)"],
["E14","J5 Benefits","Karnataka","JSY rules and documents","Programme design","Rs 700/600/500; mother card; BPL card","S08",V,"Strong (official portal)","Document checklist in prototype"],
["E15","J5 Benefits","Kerala","JSY rules","Programme design","BPL aged 19+ and SC/ST; Rs 700/600/500","S14",V,"Moderate (2020 page)","Age rule conflicts with national 2025 statement"],
["E16","J5 Benefits","Kerala","JSSK entitlements","Programme design","Meals 3/7 days; OP fee waiver; care to 42 days; newborns to 30 days","S13",V,"Strong (official, 2025)","Kerala design more detailed than KA portal"],
["E17","J5 Benefits","Tamil Nadu","State cash top-up","Programme design","MRMBS Rs 18,000 (Rs 14,000 cash + 2 kits) co-branded with PMMVY 2.0","S10",V,"Strong (budget document)","Largest state cash support among the three"],
["E18","J5 Benefits","Three states","JSSK beneficiaries FY2024-25","Implementation","KA 5,10,341 women / 69,750 infants; KL 4,76,211 / 25,662; TN 13,68,660 / 74,477","S07",V,"Strong (administrative)","Shows programme reach; not coverage rate"],
["E19","J5 Benefits","Three states","JSY expenditure FY2023-24 (Rs lakh)","Implementation","KA 4,391.89; KL 1,143.47; TN 2,385.29","S06",V,"Strong (administrative)","Spending, not beneficiary counts"],
["E20","J5 Transport","Three states","Emergency and drop-back transport","Programme design","KA 108 Arogya Kavacha + Nagu Magu; KL KANIV 108 + Mathruyanam; TN 108 + JSSK-102","S08;S16;S15;S09;S10",V,"Strong (official)","Transport routes in help page"],
["E21","J6 Postnatal","Karnataka (rural)","Mother PNC within 2 days","Implementation","93.2% rural (NFHS-6); Raichur 76.1% (NFHS-5)","S01;S02",V,"Strong (state) / moderate (district)","Postnatal follow-up failure point"],
["E22","J6 Postnatal","National","ASHA incentive for postpartum danger-sign detection","Programme design","Optimizing Postnatal Care","S04",V,"Strong (official)","Assisted follow-up route"],
["E23","Digital access","Tamil Nadu","Online registration","Programme design","PICME self-registration for RCH ID; helpdesk phone; RCH ID issued by VHN/UHN","S11;S12",V,"Strong / moderate","Only state with located online maternal registration"],
["E24","Digital access","Kerala","Phone helpline","Programme design","DISHA 1056 toll-free","S17",V,"Strong (official)","Phone route for low-digital users"],
["E25","Digital access","Karnataka","Online benefit route","Programme design","No online JSY/JSSK application or tracker located; access via ASHA / health centre","S08",X,"-","Assisted route essential in KA"],
["E26","Financial protection","Karnataka","Household health insurance coverage","Implementation","63.3% total (NFHS-6) vs 31.8% (NFHS-5); Raichur 17.8% (NFHS-5)","S01;S02",V,"Strong (state)","Context for financial protection"],
]
write("evidence_matrix.csv",EM_H,EM)

G_H=["gap_id","description","why_it_matters","status","next_action","owner","priority"]
G=[
["G01","Official IIPS Raichur district NFHS-5 fact sheet values","District setting relies on secondary transcription (S02)",N,"Download Raichur PDF from rchiips.org or data.gov.in and check 9 values","Kevin Joseph","High"],
["G02","Karnataka JSY payment mode, timeline and status tracking","Users cannot check whether cash was paid",X,"Ask district RCH officer / NHM Karnataka for current JSY guideline or GO","Supervisor / Kevin Joseph","High"],
["G03","Whether BPL card is required for JSSK in Karnataka","Portal lists BPL card for a universal entitlement",N,"Confirm with NHM Karnataka or a PHC medical officer","Kevin Joseph","High"],
["G04","Current Kerala JSY age condition (19+ vs regardless of age)","State page dated 2020 conflicts with 2025 national statement",N,"Check latest NHM Kerala guideline","Kevin Joseph","Medium"],
["G05","Kerala JSSK newborn age limit (30 days vs one year nationally)","Affects sick-infant entitlement",N,"Check NHM Kerala / national JSSK guideline","Kevin Joseph","Medium"],
["G06","JSSK/JSY grievance channels and numbers for all three states","Users need a complaint route when charged",X,"Locate official grievance mechanism (state NHM)","Kevin Joseph","High"],
["G07","Karnataka 104 Arogya Sahayavani official details","Potential phone route; not shown in app",N,"Re-open NHM Karnataka page or GO","Kevin Joseph","Medium"],
["G08","Verified facility directory for Raichur (PHC/CHC/FRU)","Prototype cannot show named facilities",X,"Request official facility list (HMIS / district health office); keep synthetic rows isolated","Athul Krishna V K / Kevin Joseph","Medium"],
["G09","National NHM JSSK/JSY guideline pages and 17th CRM report","nhm.gov.in did not respond on 17 Dec 2026",N,"Retry and add page-level citations","Kevin Joseph","Medium"],
["G10","Referral completion / feedback data for maternal referrals in Karnataka","Failure point F2 lacks implementation data",X,"Search HMIS / CRM / district reports; ask supervisor","Sathyanarayana V (on return) / Kevin Joseph","Medium"],
["G11","Multilingual (Kannada) and disability-accessible benefit materials","Digital inclusion",X,"Check NHM Karnataka IEC materials; translate prototype text","Team","Medium"],
["G12","Karnataka state cash top-up (e.g. Prasoothi Araike)","Possible state equivalent of TN MRMBS",X,"Locate official GO / WCD Karnataka page","Kevin Joseph","Low"],
["G13","Real-user usability testing","Only synthetic walkthroughs done",X,"Seek supervisor/ethics guidance before any user testing","Supervisor","Medium"],
]
write("information_gaps.csv",G_H,G)

D_H=["decision_id","date","decision","options_considered","rationale","evidence_ids","made_by","status","needs_supervisor_confirmation"]
D=[
["DEC01","2026-12-17","Primary pathway: maternal and newborn care in government services","As set in workplan","Covers registration, ANC, referral, delivery, benefits and follow-up in one continuum","E01-E22","Kevin Joseph (interim coordinator)","Confirmed","No"],
["DEC02","2026-12-17","Karnataka setting: rural Raichur district","State-level only (earlier DEC002 on main); Yadgir; Kalaburagi (Gulbarga); Koppal; Raichur","In the NFHS-5 district data (30 districts) Raichur ranks among the four weakest on all of: institutional births (88.9%, 2nd lowest after Kalaburagi 88.7%), mother PNC within 2 days (76.1%, 3rd lowest), out-of-pocket spend per public-facility delivery (Rs 6,277, 4th highest) and household insurance coverage (17.8%, 3rd lowest). Kalaburagi and Yadgir were close alternatives. Supersedes earlier state-only setting.","E02;E10;E12;E21;E26","Kevin Joseph (interim coordinator)","Provisional","Yes - district values are secondary transcriptions (G01)"],
["DEC03","2026-12-17","Benefit 1: JSSK (free delivery and newborn care)","JSSK; PMSMA; SUMAN; PM-JAY","Directly on the delivery pathway; implemented in all three states; verified state-level design detail available for each","E11;E16;E18","Kevin Joseph (interim coordinator)","Confirmed","No"],
["DEC04","2026-12-17","Benefit 2: JSY (conditional cash for institutional delivery); TN Dr. Muthulakshmi Reddy scheme and PMMVY recorded as state/central context in the 'state_variation' field, not as a third benefit","JSY; Dr. MRMBS (TN only); PMMVY","JSY exists in all three states with verified rules (HPS); MRMBS is TN-only so would not allow identical three-state comparison","E13;E14;E15;E17","Kevin Joseph (interim coordinator)","Confirmed","No"],
["DEC05","2026-12-17","Use NFHS-6 (2023-24, released May 2026) as the main indicator source; keep NFHS-5 only as comparison and for district baseline","NFHS-5 only; NFHS-6","NFHS-6 is the latest official survey; earlier repo values were inconsistent across two files","E01;E04;E09","Kevin Joseph (interim coordinator)","Confirmed","No"],
["DEC06","2026-12-17","Merge data/indicators.csv and data/state_indicators.csv into one canonical data/indicators.csv","Keep both; merge","Starter files duplicated indicators with conflicting values (e.g. Kerala ANC4 78.6 vs 81.3 in fact sheet; KA PNC 88.5 vs 87.4)","E01;E04;E21","Kevin Joseph (interim coordinator)","Confirmed","No"],
["DEC07","2026-12-17","Remove synthetic facilities from the app; keep them only in data/synthetic/ labelled SYNTHETIC; show facility types instead","Keep demo rows in app; delete; isolate","No verified facility directory; avoids presenting synthetic facilities as real","G08","Kevin Joseph (interim coordinator)","Confirmed","No"],
["DEC08","2026-12-17","Implement modules (search, patient_journey, referral_guidance, benefit_comparison) plus new data_loader, safety, help_routes","Remove empty modules; implement","Separates logic from UI so it can be tested","-","Kevin Joseph (interim coordinator)","Confirmed","No"],
["DEC09","2026-12-17","Show only contacts found in official sources; exclude Karnataka 104","Show all known numbers; verified only","Evidence rule: no unverified contacts","G07","Kevin Joseph (interim coordinator)","Confirmed","No"],
["DEC10","2026-12-17","Work on branch kevin-project in somebeing2/uhc; do not modify upstream AthulKrishnaVK/uhc; do not merge to main","-","Workplan instruction","-","Kevin Joseph (interim coordinator)","Confirmed","No"],
["DEC11","2026-12-17","Contributions recorded honestly: leader's assigned work completed by interim coordinator; AI assistance disclosed","-","Integrity requirement","-","Kevin Joseph (interim coordinator)","Confirmed","Yes - supervisor to note leader unavailability"],
]
write("decision_log.csv",D_H,D)

C_H=["member","assigned_role","original_assignment","actual_contribution","evidence_in_repo","dates","notes"]
C=[
["Sathyanarayana V","Assigned team leader","UHC service access and continuity (pathway, referral, follow-up)","No contribution recorded in this repository during this work session; was unavailable","None","-","Work originally assigned to him (pathway, continuity, referral, failure points, coordination) was completed by Kevin Joseph as interim coordinator because the leader was unavailable. Nothing in this package is attributed to him."],
["Kevin Joseph","Interim project coordinator (assigned focus: digital access to health benefits)","Digital access to health benefits; two-benefit comparison","Coordination; setting and benefit decisions; source verification and register; evidence matrix, gaps, decision log; two-benefit three-state comparison; journey map, pathway table and failure points (leader's area, done in his absence); restructuring of the prototype (data, modules, tests, safety, offline routes); synthetic testing; report, presentation, handover, manifest","Commits on branch kevin-project (17 Dec 2026); earlier evidence-file commits on main (17 Dec 2026, 09:25-09:28 IST) superseded on kevin-project","2026-12-17","Used an AI assistant (Grok Bot) for drafting, source retrieval and coding; Kevin is responsible for checking and submitting the work."],
["Athul Krishna V K","Prototype lead","Health-service navigation prototype","Authored the starter Streamlit app (app.py, page structure, styling), starter data CSVs, empty module files and research/evidence_brief.md","Initial commit 16f1392 (16/17 Dec 2026)","2026-12-16","Starter UI design and evidence_brief.md retained; data and logic restructured by Kevin. Athul should review the restructured app (see docs/technical_handover.md)."],
]
write("contribution_record.csv",C_H,C)

from modules.data_loader import load
from modules import benefit_comparison as bc
cmp = load("comparison")
rows=[]
for b in bc.BENEFITS:
    w = bc.wide(cmp, b)
    for field, r in w.iterrows():
        rows.append([b, field] + [r[s] for s in bc.STATES])
write("benefit_comparison_wide.csv",["benefit","field"]+bc.STATES,rows)
