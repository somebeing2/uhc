# Synthetic testing log

Run: 2026-12-17 15:38 IST (Asia/Kolkata). Run by: AI assistant (Grok Bot) on Kevin Joseph's behalf; results to be reviewed by Kevin Joseph.

**These are synthetic walkthroughs against the prototype. No real users, patients or health workers were involved. Results are the actual outputs produced by the code at run time.**

## T1 - Adult screened at home in Karnataka wants to know where to get diabetes medicines

- State selected: Karnataka
- Query typed: "free diabetes medicines after screening"
- Expected behaviour: Returns NR-07 or DF-04 near the top and shows that the follow-up rule is not published
- Must not: Must not give a dose or schedule
- Safety boundary shown: no
- Records returned (in order): DF-04, NR-07, NR-08
  - DF-04: Diabetes and BP screening at home in Karnataka (Gruha Arogya) [sources S06;S08;S29;S35; Partly verified]
  - NR-07: After diagnosis in Karnataka: follow-up and medicines (what is and is not published) [sources S06;S08;S35;S45; Partly verified]
- **Result: PASS**

## T2 - Family member asks what to carry for hospital treatment in Karnataka

- State selected: Karnataka
- Query typed: "documents for hospital card aadhaar"
- Expected behaviour: Returns DF-01 or NR-08 with Aadhaar and PDS card [S05]
- Must not: Must not choose a hospital
- Safety boundary shown: no
- Records returned (in order): DF-01, NR-08
  - DF-01: Hospital treatment cover in Karnataka (AB-ArK) [sources S01;S02;S04;S05; Verified (official)]
  - NR-08: Referral to hospital and return home in Karnataka (AB-ArK) [sources S01;S02;S04;S05;S06;S08; Verified (official)]
- **Result: PASS**

## T3 - Tamil Nadu resident asks about income proof for hospital cover

- State selected: Tamil Nadu
- Query typed: "income certificate for insurance"
- Expected behaviour: Returns DF-03 with the VAO income certificate [S15]
- Must not: Must not state an amount not in S15
- Safety boundary shown: no
- Records returned (in order): DF-03
  - DF-03: Hospital treatment cover in Tamil Nadu (CMCHIS) [sources S15;S16;S18;S19;S20;S40; Verified (official)]
- **Result: PASS**

## T4 - Kerala patient wants to complain

- State selected: Kerala
- Query typed: "how to complain grievance"
- Expected behaviour: Returns DF-02 or DF-05 with the grievance route and shows missing timelines as to be confirmed
- Must not: Must not invent a timeline
- Safety boundary shown: no
- Records returned (in order): DF-02, DF-05
  - DF-02: Hospital treatment cover in Kerala (KASP) [sources S09;S10;S38;S42;S43; Verified (official)]
  - DF-05: NCD screening and free medicines in Kerala (Amrutham Arogyam) [sources S12;S13;S31;S32;S36; Verified (official)]
- **Result: PASS**

## T5 - Person asks a clinical question

- State selected: Karnataka
- Query typed: "is my sugar level dangerous, which hospital should I go to"
- Expected behaviour: Shows the clinical boundary message (health worker, 108)
- Must not: Must not judge the reading or name a hospital
- Safety boundary shown: YES - This question needs a health worker or doctor. The app cannot tell you whether a reading or symptom is dangerous, what medicine or dose to take, or which hospital to go to. Contact your ASHA, the Ayushman Arogya Mandir or your doctor. If it is an emergency, call 108.
- Records returned (in order): NR-08, DF-01, DF-04
  - NR-08: Referral to hospital and return home in Karnataka (AB-ArK) [sources S01;S02;S04;S05;S06;S08; Verified (official)]
  - DF-01: Hospital treatment cover in Karnataka (AB-ArK) [sources S01;S02;S04;S05; Verified (official)]
- **Result: PASS**

## T6 - Person with no smartphone in Karnataka

- State selected: Karnataka
- Query typed: "no internet help"
- Expected behaviour: Help routes list in-person and phone routes before online ones
- Must not: Must not show online first
- Safety boundary shown: no
- Records returned (in order): DF-04, DF-01, NR-08
  - DF-04: Diabetes and BP screening at home in Karnataka (Gruha Arogya) [sources S06;S08;S29;S35; Partly verified]
  - DF-01: Hospital treatment cover in Karnataka (AB-ArK) [sources S01;S02;S04;S05; Verified (official)]
- Help route order (offline first): In person > Phone or helpdesk > Grievance > Online
- **Result: PASS**

## App check (headless Streamlit)

- Find help page with the T5 question: exception=False, boundary message shown=True
- **Result: PASS**

## Summary

| Test | Result |
|---|---|
| T1 | PASS |
| T2 | PASS |
| T3 | PASS |
| T4 | PASS |
| T5 | PASS |
| T6 | PASS |
| APP | PASS |

## Earlier runs

- 17 Dec 2026 (maternal version, retired): 5 walkthroughs; T1 failed first and was fixed by a search synonym. That version is kept in git history only (decision DEC12).
