# Group A - Six-slide presentation (Markdown version)
Generated deck: Group_A_Presentation.pptx (built by scripts/build_slides.py). Speaker notes carry the source URLs.

## Slide 1 - Inclusive UHC and digital access: maternal and newborn care navigation in rural Raichur, Karnataka
- Question: how can a woman move from recognising a pregnancy or newborn need to care, benefits, completed referrals and follow-up - even with little digital access?
- Benefits compared: JSSK (free delivery and newborn care) and JSY (cash for institutional delivery) in Karnataka, Kerala and Tamil Nadu
- Team: Sathyanarayana V (leader, unavailable) | Kevin Joseph (interim coordinator) | Athul Krishna V K (prototype)

## Slide 2 - Seven steps, and a person helps at every one
- Journey map J1-J7 (docs/journey_map.png)
- Karnataka: no online JSY/JSSK application or tracker located; ASHA and nearest health centre are the official route (S08)
- Tamil Nadu: PICME online self-registration for RCH ID plus helpdesk (S11)
- Kerala: DISHA 1056 helpline; Mathruyanam free ride home (S17, S15)
- 108 emergency ambulance verified in all three states

## Slide 3 - High state coverage, but Raichur and early care lag
- 77.3% of rural Karnataka mothers had a first-trimester check-up (NFHS-6, S01)
- 88.9% institutional births in Raichur vs 97.0% state (NFHS-5; Raichur needs confirmation, S02)
- Rs 6,277 average out-of-pocket per public-facility delivery in Raichur (NFHS-5, S02, needs confirmation)

| Indicator | Karnataka rural (NFHS-6) | Raichur (NFHS-5)* |
|---|---|---|
| 4+ antenatal visits | 81.9% | 67.5% |
| Mother postnatal care within 2 days | 93.2% | 76.1% |
| Births in public facility | 68.4% | 64.4% |
| Household health insurance | 68.1% | 17.8% |

## Slide 4 - Same national design; state detail and tracking differ
| | Karnataka | Kerala | Tamil Nadu |
|---|---|---|---|
| JSSK - what you get | Free delivery incl. caesarean, medicines, tests; meals 2/7 days; free ride home (Nagu Magu) | Free care incl. caesarean; meals 3/7 days; OP fee waiver; care to 42 days; newborns to 30 days* | Free delivery, caesarean, medicines, tests, blood, diet, transport; JSSK-102 drop-back |
| JSY - amount | Rs 700 rural / 600 urban; Rs 500 home (BPL, SC/ST) | Rs 700/600/500; BPL aged 19+* and SC/ST | Rs 700 rural / 600 urban |
| State top-up (context) | Madilu 19-item kit | Mathruyanam transport | Dr. Muthulakshmi Reddy scheme: Rs 18,000 (first pregnancy) |
| Online route | Not located | DISHA 1056 (phone) | PICME registration |
| Payment / grievance tracking | Not located | Not located | Not located (JSY payment) |

*Conflicts with national rule - needs confirmation.

## Slide 5 - A safe, source-linked navigator that works offline-first
- 10 records with sources, status and date; 2 x 3 x 11 comparison; offline-first help routes
- Safety: never diagnoses or picks a hospital; boundary message for clinical questions; referral checklist only after clinician advice
- 19 automated tests pass; 5 synthetic walkthroughs pass (T1 after one fix). Synthetic - not user research.

## Slide 6 - Fix the joins between steps, and confirm the evidence first
| Failure point | Recommendation |
|---|---|
| F1 Late registration | ASHA early outreach; consider Karnataka self-registration with ASHA back-up |
| F2 Referral not completed | Staff write destination and date; feedback to referring PHC; high-risk call follow-up |
| F3 Spending despite JSSK | Show entitlements and a grievance route in Kannada at facilities |
| F4 JSY papers and payment unclear | One current rule sheet; payment status via ASHA or SMS |
| F5 Postnatal follow-up missed | Discharge-to-ASHA handover list and reminder calls |

For supervisor confirmation: Raichur setting; JSSK + JSY; conflicting rules (KA JSSK BPL card, KL JSY age, KL newborn age); leader's workstream review; approval route for real-user testing.
