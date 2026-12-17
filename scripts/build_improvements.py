"""Writes research/failure_points.csv, research/improvements.csv, research/recommendations.csv and docs/failure_points.md
(the leader-row content: five failure points and five prioritised improvements with responsible institutions).
Drafted by the AI assistant (Grok Bot) on Kevin Joseph's behalf as interim coordinator; for review by Sathyanarayana V and the supervisor."""
import csv, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
def write(name, h, rows):
    with open(ROOT/"research"/name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(h); w.writerows(rows)
    print(name, len(rows))
FH = ["id","pathway_step","failure_point","evidence","sources","status"]
F = [
 ["FP1","P1 Screening at home","Who is covered and how to ask for a visit is not officially published","Age 30+ and 14 conditions only in a news report and a social media post; no order on the Commissionerate listing","S07;S08;S45","Verified (secondary) / Not found"],
 ["FP2","P2 Recording and diagnosis","The patient receives no record of the screening result or next date","CHO enters data in the NCD portal; no printed or digital record for the patient described","S06;S08","Not found"],
 ["FP3","P4 Routine follow-up","Follow-up interval, medicine refill rule and referral criteria are not published","Sources say progress is monitored and medicines are free at the AAM, but give no rules","S08;S45","Not found"],
 ["FP4","P5-P7 Referral, hospital, discharge","No link between the community record and the AB-ArK hospital episode; discharge handover to the AAM not described","AB-ArK uses Aadhaar and the ArKID; screening needs no identity; no source describes the link","S01;S08","Not found"],
 ["FP5","P6 Hospital treatment","Citizen cannot check card, remaining cover or claim; grievance status not visible","Hospital login only on the AB-ArK portal; state iPGRS is general, no scheme-specific route","S01;S35","Not found"],
]
write("failure_points.csv", FH, F)
IH = ["rank","id","improvement","addresses","responsible_institution","supporting_actors","link_to_recommendations","expected_effect_hypothesis","why_this_rank"]
I = [
 [1,"I1","Publish the Gruha Arogya government order, handbook and follow-up rules (target group, conditions, re-screening interval, refill rule, referral criteria)","FP1, FP3","Health and Family Welfare Department, Karnataka (Commissionerate)","NHM Karnataka NCD cell","R1, R6","Rules move from secondary to official; patients and AAM staff share one reference; the pathway becomes auditable","Every other change depends on published rules"],
 [2,"I3","Use one patient identifier from screening onwards and carry it on the referral slip and the discharge summary, linking the NCD record and the AB-ArK episode","FP4","Health and Family Welfare Department, Karnataka, with Suvarna Arogya Suraksha Trust (SAST)","AAM and hospital staff","R7","Continuity becomes visible; the AAM learns about admissions and discharges","Smallest change that closes the gap in the middle of the pathway"],
 [3,"I2","Give every screened person a patient-held slip (printed; SMS where a phone is available) with the result category, the AAM to visit and the next date","FP2, FP3","NHM Karnataka (NCD programme)","ASHAs and CHOs","R6","Patients know their next step without a portal; works for people with no internet","Low cost; serves people with limited digital access directly"],
 [4,"I4","Make follow-up assisted-first: ASHA and AAM as the first route, with the state helpline (104) and scheme helplines listed for questions; add a citizen view of next date and medicines only after the rules exist","FP3, FP5","NHM Karnataka and AAM teams","Health and Family Welfare helpline (104)","R6, R10","Fewer missed follow-ups among people who cannot use apps (to be tested)","Depends on I1 and I2"],
 [5,"I5","Add a citizen view of the ArKID and remaining family cover to the AB-ArK portal, and give every complaint a receipt, status and time limit","FP5","Suvarna Arogya Suraksha Trust (SAST)","Praja Seve iPGRS (grievances)","R3, R8","Fewer counter queries; complaints can be tracked","Builds on existing identity checks; benefits mainly hospital-stage users"],
]
write("improvements.csv", IH, I)
RH = ["id","recommendation","finding","institution","expected_effect_hypothesis"]
RR = [
 ["R1","Publish the Gruha Arogya order, handbook and screening protocol on the Commissionerate site","F3, F6, L5","Health and Family Welfare Department, Karnataka","Age threshold and disease list move from secondary to official"],
 ["R2","Publish one dated CMCHIS package and hospital master","F7","TNHSP and CMCHIS project office","The procedure and hospital figures converge"],
 ["R3","Add a citizen view of the ArKID and remaining family cover to the AB-ArK portal","F1, F4","SAST, Karnataka","Citizens can check cover before travelling"],
 ["R4","Show KASP registration status and grievance tracking on the linked CGRMS portal","F1, F5","State Health Agency, Kerala","Applicants see where a card or complaint stands"],
 ["R5","Publish a beneficiary definition note reconciling about 64 lakh with 78,83,794","F7","State Health Agency, Kerala","One beneficiary figure with a date and definition"],
 ["R6","Publish Gruha Arogya follow-up rules: re-screening interval, refill rule, referral criteria","F3, ch. 7","Health Department and NHM, Karnataka","Patients and AAM staff know what to expect"],
 ["R7","Create a diabetes patient card or identifier linking Gruha Arogya and AB-ArK records","F2, ch. 7","Health Department, Karnataka and SAST","One reference follows the patient"],
 ["R8","Adopt a published grievance service standard on the NHM Tamil Nadu model","F5","All six scheme agencies","Receipt, status and time limit for every complaint"],
 ["R9","Add a what-to-bring checklist and document guidance to the CMCHIS online tiles","F3","TNHSP","Fewer incomplete applications"],
 ["R10","Run a supervised, logged-in test of the CMCHIS tiles and the NHA portals","F1, F2","Group A, with supervisor approval","Unverified functions become evidence"],
]
write("recommendations.csv", RH, RR)
def mdt(h, rows): return "\n".join(["| " + " | ".join(h) + " |", "|" + "---|"*len(h)] + ["| " + " | ".join(str(x) for x in r) + " |" for r in rows])
doc = ["# Failure points and five prioritised improvements (Karnataka diabetes follow-up pathway)", "",
       "Drafted by the AI assistant (Grok Bot) on behalf of Kevin Joseph (interim coordinator), covering the leader's task while Sathyanarayana V was unavailable. For review by Sathyanarayana V and the supervisor. Expected effects are hypotheses.", "",
       "## Failure points", "", mdt(FH, F), "", "## Five prioritised improvements", "", mdt(IH, I), "", "Maps: docs/maps/fig8_KA_diabetes_pathway_current.mmd (current) and fig9_KA_diabetes_pathway_proposed.mmd (proposed)."]
(ROOT/"docs"/"failure_points.md").write_text("\n".join(doc) + "\n", encoding="utf-8")
print("docs/failure_points.md")
