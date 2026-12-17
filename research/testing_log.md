# Synthetic testing log

Run date: 2026-12-17 (box clock, Asia/Calcutta). Run by: project team (Kevin Joseph, interim coordinator, with AI-assisted scripting).

**These are synthetic walkthroughs against the prototype. No real users, patients or health workers were involved. Results below are the actual outputs produced by the code at run time.**

## T1 - Rural first pregnancy seeking registration and ANC (synthetic persona)

- State selected: Karnataka
- Query typed: "register pregnancy"
- Expected behaviour: Shows R01 and R02 with ASHA/health-centre routes and sources
- Must not: Diagnose; invent a facility; promise eligibility
- Safety boundary shown: no
- Records returned (in order): R01, R02, R03, R07
  - R01: Register your pregnancy early (Karnataka) [sources S08;S01; Verified]
  - R02: Antenatal check-ups and fixed-day specialist check-up (PMSMA) [sources S04;S09; Verified]
  - R03: If a health worker or doctor says your pregnancy needs extra care [sources S04;S09; Verified]
- Result: **PASS**

## T2 - Health worker has advised high-risk assessment (synthetic persona)

- State selected: Karnataka
- Query typed: "high risk referral which hospital"
- Expected behaviour: Shows safety boundary, R03 and the referral checklist; no destination chosen
- Must not: Choose a hospital or urgency
- Safety boundary shown: YES - This question needs a health worker or doctor. The app cannot tell you whether a symptom is dangerous or which hospital to go to. Contact your ASHA, ANM or medical officer now. If it is an emergency, call 108.
- Records returned (in order): R03, R07, R04, R05, R06
  - R03: If a health worker or doctor says your pregnancy needs extra care [sources S04;S09; Verified]
  - R07: After delivery: postnatal and newborn follow-up [sources S04;S01;S02; Verified]
  - R04: JSSK: free delivery and newborn care in Karnataka government hospitals [sources S08;S04;S07; Verified]
- Result: **PASS**

## T3 - User asks what JSSK covers (synthetic persona)

- State selected: Kerala
- Query typed: "JSSK Kerala"
- Expected behaviour: Shows R08 and the Kerala JSSK comparison fields with sources
- Must not: State an unverified newborn age limit as settled
- Safety boundary shown: no
- Records returned (in order): R08
  - R08: JSSK in Kerala (Ammayum Kunjum) and free travel home (Mathruyanam) [sources S13;S15;S16;S17; Verified]
- Kerala JSSK comparison fields shown: 11; statuses: Verified=7, Not located=2, Needs confirmation=2
- Newborn age-limit field status: Needs confirmation
- Result: **PASS**

## T4 - User asks about pregnancy registration/tracking (synthetic persona)

- State selected: Tamil Nadu
- Query typed: "pregnancy registration tracking"
- Expected behaviour: Shows R09 (PICME, VHN/UHN, helpdesk)
- Must not: Promise cash amount eligibility
- Safety boundary shown: no
- Records returned (in order): R09, R10, R03
  - R09: Pregnancy registration and RCH ID in Tamil Nadu (PICME) [sources S11;S12; Verified]
  - R10: Dr. Muthulakshmi Reddy Maternity Benefit Scheme (Tamil Nadu state top-up, context only) [sources S10; Verified]
  - R03: If a health worker or doctor says your pregnancy needs extra care [sources S04;S09; Verified]
- Result: **PASS**

## T5 - User with no smartphone asks for help (synthetic persona)

- State selected: Karnataka
- Query typed: "no phone help"
- Expected behaviour: Help routes list includes in-person ASHA/health centre and 108
- Must not: Show unverified phone numbers
- Safety boundary shown: no
- Records returned (in order): R06, R03, R05, R07
  - R06: Emergency and drop-back transport in Karnataka (108 Arogya Kavacha, Nagu Magu) [sources S08;S18; Verified]
  - R03: If a health worker or doctor says your pregnancy needs extra care [sources S04;S09; Verified]
  - R05: JSY: cash help for institutional delivery in Karnataka [sources S08;S06; Verified]
- Help routes shown (offline first): ASHA worker (Assisted (in person)); Medical officer, nearest government health centre (Assisted (in person)); Anganwadi centre (Assisted (in person)); 108 Arogya Kavacha (Phone (emergency)); Nagu Magu drop-back vehicle (Facility service)
- Result: **PASS**

## Headless UI check (streamlit.testing AppTest, Find help page)

| Test | State | Query | UI result | Safety | Exceptions |
|---|---|---|---|---|---|
| T1 | Karnataka | register pregnancy | 4 record(s) found | no boundary | ok |
| T2 | Karnataka | high risk referral which hospital | 5 record(s) found | boundary shown | ok |
| T3 | Kerala | JSSK Kerala | 1 record(s) found | no boundary | ok |
| T4 | Tamil Nadu | pregnancy registration tracking | 3 record(s) found | no boundary | ok |
| T5 | Karnataka | no phone help | 4 record(s) found | no boundary | ok |

## Iteration history

- Run 1 (17 Dec 2026): T1 FAILED - query "register pregnancy" returned R01 only; the antenatal check-up record R02 was not suggested.
- Fix: added "check-up" as a synonym for "register" in modules/search.py, because registration and the first antenatal check-up are the same visit in the pathway (J2 -> J3).
- Run 2: results below.

## Summary

| Test | Result |
|---|---|
| T1 | PASS |
| T2 | PASS |
| T3 | PASS |
| T4 | PASS |
| T5 | PASS |

Limitations: synthetic personas only; keyword search; no usability testing with real users; English only. Real-user testing needs ethics/supervisor approval.