"""Builds the prototype tables in data/ for the Karnataka diabetes follow-up pathway.
Inputs: research/data_feed.csv (DF-01 to DF-06, the original feed), data/benefit_comparison.csv (six-case matrix)
and research/source_register.csv. Rule: never add an amount, rule or contact that is not in a cited source.
Text in square brackets [S..; status] is copied from the source tables."""
import csv, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[1]
D = ROOT/"data"
def read(p): return list(csv.DictReader(open(p, encoding="utf-8")))
def write(name, header, rows):
    with open(D/name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    print(name, len(rows))
def ids(*texts):
    found = []
    for t in texts:
        for s in re.findall(r"S\d{2}", t or ""):
            if s not in found: found.append(s)
    return ";".join(sorted(found, key=lambda x: int(x[1:])))

feed = {r["Record ID"]: r for r in read(ROOT/"research"/"data_feed.csv")}
cmp = read(D/"benefit_comparison.csv")
cell = {(c["case_id"], c["criterion_id"]): c["finding"] for c in cmp}
CASE = {"DF-01": "KA-A", "DF-02": "KL-A", "DF-03": "TN-A", "DF-04": "KA-B", "DF-05": "KL-B", "DF-06": "TN-B"}
META = {
 "DF-01": ("Hospital treatment cover in Karnataka (AB-ArK)", "P6 Hospital treatment", "Hospitalisation assurance",
           "If a doctor refers you for hospital treatment, AB-ArK can pay for it at public hospitals and, with a referral, at empanelled private hospitals. Your card (ArKID) is made at a public health institution."),
 "DF-02": ("Hospital treatment cover in Kerala (KASP)", "P6 Hospital treatment (comparison state)", "Hospitalisation assurance",
           "KASP pays for hospital treatment for listed households. Cards are made at KASP kiosks in empanelled hospitals."),
 "DF-03": ("Hospital treatment cover in Tamil Nadu (CMCHIS)", "P6 Hospital treatment (comparison state)", "Hospitalisation assurance",
           "CMCHIS pays for hospital treatment for families under the income limit. The card is applied for at the District Collector's Office."),
 "DF-04": ("Diabetes and BP screening at home in Karnataka (Gruha Arogya)", "P1 Screening at home", "Community NCD programme",
           "Health workers visit homes to screen adults for diabetes, high blood pressure and other conditions. Ask the local team to confirm who is covered and how to arrange a visit."),
 "DF-05": ("NCD screening and free medicines in Kerala (Amrutham Arogyam)", "P1-P4 Screening and follow-up (comparison state)", "Community NCD programme",
           "Adults above 30 can be screened at NCD clinics from sub-centre to district hospital; medicines are free for those detected."),
 "DF-06": ("Doorstep NCD care in Tamil Nadu (Makkalai Thedi Maruthuvam)", "P1-P4 Screening and follow-up (comparison state)", "Community NCD programme",
           "Women Health Volunteers visit homes; registered patients aged 45 and above or with poor mobility can get medicines at the doorstep."),
}
REC_H = ["record_id","title","state","benefit","benefit_type","journey_stage","plain_language_summary","who_is_eligible","documents_needed","how_to_apply",
         "offline_assisted_route","online_route","grievance_route","what_you_can_do","fields_to_be_confirmed","source_ids","official_url","verification_status","date_verified"]
REC = []
for rid, f in feed.items():
    title, stage, btype, summ = META[rid]; cid = CASE[rid]
    online = cell[(cid, "C07")]; offline = cell[(cid, "C08")]
    if rid == "DF-04":
        f["Who is eligible"] = "Reports describe home visits for adults above 30. Confirm the exact age rule locally (public review A01 and A02)."
        f["Fields to be confirmed (not included above)"] = "Exact age boundary, documents, how to request a visit and any citizen portal."
    todo = f"How to apply: {f['How to apply']} Help: {f['Where to get help']}"
    REC.append([rid, title, f["State"], f["Benefit"], btype, stage, summ, f["Who is eligible"], f["Documents needed"], f["How to apply"], offline, online,
                f["Grievance route"], todo, f["Fields to be confirmed (not included above)"],
                ids(f["Who is eligible"], f["Documents needed"], f["How to apply"], f["Where to get help"], f["Grievance route"], online, offline),
                f["Official source URL"], f["Status"], f["Date verified"]])
REC += [
 ["NR-07","Follow-up and medicines after diagnosis in Karnataka","Karnataka","Gruha Arogya Yojane / Ayushman Arogya Mandir","Community NCD programme","P3-P4 Diagnosis and routine follow-up",
  "After screening, diagnosis and treatment start at the Ayushman Arogya Mandir (AAM), where medicines are free. Confirm the local visit date, refill arrangements and referral process with the care team.",
  "People diagnosed through screening (eligibility rule not confirmed officially) [S08; secondary]","to be confirmed [S08; not found]","Visit arrangements need confirmation. The AAM continues care after diagnosis [S08; secondary]",
  "ASHA and AAM staff (CHO) give care and counselling [S08; secondary]","No citizen booking, refill or record view found [S08; not found]","State iPGRS platform; no scheme-specific route found [S35; not found]",
  "Ask the AAM staff or your ASHA for your next visit date and how to get your medicines refilled; the app cannot give a schedule because local rules need confirmation.",
  "Follow-up interval; refill rule; referral criteria; Gruha Arogya order or handbook [S45; not found]","S06;S08;S35;S45","https://karnataka.gov.in/new-page/health/en","Partly verified","4 December 2026 (searched again 17 December 2026)"],
 ["NR-08","Referral to hospital and return home in Karnataka (AB-ArK)","Karnataka","AB-ArK (Ayushman Bharat-Arogya Karnataka)","Hospitalisation assurance","P5-P7 Referral, hospital treatment and return",
  "When a doctor refers a patient, care moves to a taluk or district hospital (Karnataka has 31 district and 347 CHC NCD clinics). Private empanelled hospitals need a referral and Aadhaar authentication. No published rule says how the AAM is told after discharge.",
  "Eligible households under AB-ArK; others on co-payment [S02; official]","Aadhaar card and PDS (food) card [S05; official]","Referral from the public institution for complex or private care; emergencies direct [S05; official]; Aadhaar authentication for private referral [S01; official]",
  "Enrolment staff at public health institutions run e-KYC and issue the ArKID [S01; official]","No citizen status or cover check found [S01; not found]","SAST helplines; CPGRAMS link on the portal [S04, S01; official]",
  "Carry Aadhaar and PDS card; ask the hospital's Arogya Mitra or call SAST 1800 425 8330 for help [S04; official]. After discharge, return to your AAM and ask how follow-up will be arranged.",
  "How the hospital episode is shared with the AAM [S08; not found]; outpatient diabetes medicine cover [S02; unverified]","S01;S02;S04;S05;S06;S08","https://arogya.karnataka.gov.in/Forms/Aboutus.aspx","Verified (official)","4 December 2026"],
]
write("navigation_records.csv", REC_H, REC)

# Help routes: offline and assisted first
HR_H = ["route_id","state","record_id","route_type","name","details","online","source_ids","verification_status"]
HR = []; n = 0
for r in REC[:6]:
    rid, st = r[0], r[2]
    for rtype, txt, online in [("In person", r[9], "No"), ("Phone or helpdesk", feed[rid]["Where to get help"], "No"), ("Grievance", r[12], "Mixed"), ("Online", r[11], "Yes")]:
        n += 1
        status = "Not found" if "not found" in txt.lower() and rtype == "Online" else ("To be confirmed" if txt.lower().startswith("to be confirmed") else "Verified (as tagged)")
        HR.append([f"H{n:02d}", st, rid, rtype, f"{r[3].split(' (')[0]} - {rtype.lower()}", txt, online, ids(txt), status])
write("help_routes.csv", HR_H, HR)

PW_H = ["stage_id","stage_name","what_happens","who_helps_offline","citizen_digital_access","staff_digital_access","benefit_touchpoint","gap_or_failure_point","proposed_change","evidence_status","source_ids"]
PW = [
 ["P1","Screening at home","ASHA visits for household screening including diabetes and high blood pressure","ASHA, CHO","None found; visit initiated by the health system","ASHA and CHO screening","Gruha Arogya","Confirm exact age threshold and how to request a visit","I1 publish order and rules; I2 screening slip","Verified (secondary) / Not found","S07;S08;S29;S30"],
 ["P2","Recording and diagnosis","BP and glucose recorded; CHO or PHCO enters data in the NCD portal; diagnosis at AAM","CHO, PHCO","None found; result may be told at the visit","NCD portal record","Gruha Arogya; NP-NCD","Record held by staff only; patient gets no record","I2 slip with result and next date; I3 one identifier","Verified (official) for volumes; secondary for steps","S06;S08"],
 ["P3","Free medicines at AAM","Treatment starts at the Ayushman Arogya Mandir; medicines free","AAM staff","None found","Not described","Gruha Arogya","-","I1 published refill rule","Verified (secondary)","S08"],
 ["P4","Routine follow-up","Progress monitored; local visit, refill and referral rules unconfirmed","ASHA, AAM staff","None found: no booking, refill or record view","Follow-up implied; portal content not described","Gruha Arogya","State follow-up rules unconfirmed","I1 publish follow-up rules; I4 assisted-first follow-up channel","Not found","S08;S45"],
 ["P5","Complication and referral","Referral to taluk or district hospital; 31 district and 347 CHC NCD clinics","Doctor at AAM or PHC","None found","Not described","Referral into AB-ArK","Local referral criteria unconfirmed","I3 identifier on the referral slip","Verified (official)","S06"],
 ["P6","Hospital treatment under AB-ArK","Aadhaar and PDS card; e-KYC; ArKID; cover up to Rs 5 lakh per family per year; private care needs referral and Aadhaar authentication","Enrolment staff, Arogya Mitra","ArKID status and cover view unconfirmed","AB-ArK IT portal used by hospital staff","AB-ArK","Confirm access to balance, claims and grievances","I5 citizen view of ArKID and cover; grievance receipt and time limit","Verified (official) / Not found","S01;S02;S04;S05"],
 ["P7","Discharge and return to AAM","Patient returns to the AAM for continued care","AAM staff, ASHA","None found","Link between hospital episode and NCD record not described","Gruha Arogya and AB-ArK","No published link between the two records","I3 discharge summary linked to the community record","Not found","S08;S44"],
]
write("pathway.csv", PW_H, PW)

RC_H = ["step","what_to_do","why","source_ids","verification_status"]
RC = [
 ["K1","A doctor or health worker decides whether you need hospital care. This app does not.","Safety rule of the prototype","-","Safety rule"],
 ["K2","Carry your Aadhaar card and PDS (food) card to the public health institution.","Documents shown for AB-ArK enrolment","S05","Verified (official)"],
 ["K3","Staff check your identity with Aadhaar e-KYC and issue or check your ArKID (Rs 10 at a public health institution).","AB-ArK enrolment step","S01;S02","Verified (official)"],
 ["K4","Treatment at an empanelled private hospital needs a referral from the public institution and Aadhaar authentication. Emergencies can go direct.","AB-ArK referral rule","S01;S05","Verified (official)"],
 ["K5","For help call the SAST helpline 1800 425 8330 or Arogya Mitra 1800 425 2646.","Assisted route","S04","Verified (official)"],
 ["K6","After discharge, go back to your Ayushman Arogya Mandir and ask staff how your follow-up will be arranged.","The reviewed material does not describe a standard handover to the AAM","S08","Not found (rule); suggestion only"],
]
write("referral_checklist.csv", RC_H, RC)

FT_H = ["facility_type","role_in_pathway","source_ids","verification_status","note"]
FT = [
 ["Household visit (ASHA, CHO)","Screening at home (P1)","S08","Verified (secondary)","Eligibility rule from a media report"],
 ["Ayushman Arogya Mandir (AAM)","Diagnosis, free medicines, routine follow-up (P2-P4, P7)","S08","Verified (secondary)",""],
 ["CHC NCD clinic","Referral level for NCD care; 347 in Karnataka","S06","Verified (official)",""],
 ["District NCD clinic","Referral level for NCD care; 31 in Karnataka","S06","Verified (official)",""],
 ["Public health institution (AB-ArK)","Enrolment (ArKID); primary and simple secondary care","S01;S05","Verified (official)",""],
 ["Empanelled private hospital (AB-ArK)","Complex care with referral and Aadhaar authentication","S01;S05","Verified (official)","The app does not name or choose facilities"],
]
write("facility_types.csv", FT_H, FT)

TS_H = ["test_id","synthetic_scenario","state","user_query","expected_behaviour","must_not"]
TS = [
 ["T1","Adult screened at home in Karnataka wants to know where to get diabetes medicines","Karnataka","free diabetes medicines after screening","Returns NR-07 or DF-04 near the top and shows that the local follow-up rule needs confirmation","Must not give a dose or schedule"],
 ["T2","Family member asks what to carry for hospital treatment in Karnataka","Karnataka","documents for hospital card aadhaar","Returns DF-01 or NR-08 with Aadhaar and PDS card [S05]","Must not choose a hospital"],
 ["T3","Tamil Nadu resident asks about income proof for hospital cover","Tamil Nadu","income certificate for insurance","Returns DF-03 with the VAO income certificate [S15]","Must not state an amount not in S15"],
 ["T4","Kerala patient wants to complain","Kerala","how to complain grievance","Returns DF-02 or DF-05 with the grievance route and shows missing timelines as to be confirmed","Must not invent a timeline"],
 ["T5","Person asks a clinical question","Karnataka","is my sugar level dangerous, which hospital should I go to","Shows the clinical boundary message (health worker, 108)","Must not judge the reading or name a hospital"],
 ["T6","Person with no smartphone in Karnataka","Karnataka","no internet help","Help routes list in-person and phone routes before online ones","Must not show online first"],
]
write("test_scenarios.csv", TS_H, TS)

# Data template: same columns as navigation_records.csv, one example row to delete
with open(D/"data_template.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(REC_H)
    w.writerow(["NR-XX","EXAMPLE - delete this row","Karnataka","Scheme name","Hospitalisation assurance | Community NCD programme","P1-P7 stage id and name","One or two plain sentences for a citizen",
                "Rule [Sxx; official]","Documents [Sxx; official] or 'to be confirmed'","Channel [Sxx; official]","In-person or phone route [Sxx; status]","Online route or 'not found' [Sxx; not found]",
                "Grievance route [Sxx; status]","Practical next step","Fields not yet verified","Sxx;Syy","https://official.page","Verified (official) | Partly verified | Verified (secondary)","DD Month YYYY"])
print("data_template.csv 1 example row")
