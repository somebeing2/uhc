# Group A - six-slide presentation (text outline)

Generated from Group_A_Presentation.pptx by scripts/build_slides.py. Speaker notes are included under each slide.

## Slide 1 - Diabetes follow-up and health benefits in Karnataka
- Presenter: Kevin Joseph (interim coordinator)
- Group A | Inclusive UHC and Digital Access | South Region Internship | Sources: merged register S01-S51 (research/source_register.csv)
- Question: how does a person in Karnataka move from screening for diabetes to care, benefits, referral and follow-up, including when digital access is difficult?
- Pathway: diabetes follow-up in public primary care (Ayushman Arogya Mandirs, Gruha Arogya screening). Comparisons: Kerala and Tamil Nadu.
- Internship period: [Internship period - Kevin to fill]    Supervisor: [Supervisor name - Kevin to fill]
- Disclosure: the package was prepared with substantial AI assistance (Grok Bot) on Kevin Joseph's instructions; facts trace to the source register; no real-user testing.
- Member | Role | Presents | Contribution (see contribution record)
- Sathyanarayana V | Assigned team leader (unavailable) | Slides 2 and 4 if available; otherwise Kevin Joseph | Pathway assessment not authored by him; to review
- Kevin Joseph | Member; interim coordinator | Slides 1, 3 and 6 | Individual six-case comparison; directed the group package (prepared with AI assistance)
- Athul Krishna V K | Prototype lead | Slide 5 | Starter app and UI; to review the rebuilt prototype

Speaker notes: Introduce the question and the team. Explain that the leader, Sathyanarayana V, was unavailable, and that the pathway slides were prepared on the interim coordinator's behalf with AI assistance. Each member presents their own part.

## Slide 2 - The pathway today: gaps in the middle
- Presenter: Sathyanarayana V (if available) / Kevin Joseph
- Group A | Inclusive UHC and Digital Access | South Region Internship | Sources: merged register S01-S51 (research/source_register.csv)
- Burden (NFHS-6, S46): high blood sugar or on medicine - Karnataka women 22.3%, men 26.1% (NFHS-5: 14.0%, 15.6%).
- Scale: 2,44,53,431 diabetes screenings and 19,76,704 diagnoses on Karnataka's NCD portal in 2024-25 (S06).
- Documented: household screening, free medicines at the AAM, referral to 31 district / 347 CHC NCD clinics, AB-ArK hospital cover up to Rs 5 lakh per family (S06, S02).
- Not published: follow-up interval, refill rule, referral criteria; the link from the hospital episode back to the AAM (S08, S45; not found).
- Citizen digital access: none until the ArKID card at hospital; no status view (S01; not found).

Speaker notes: Walk through the seven steps. Stress that follow-up rules are not published and that no source describes how the hospital informs the AAM. Burden: NFHS-6 22.3% of women and 26.1% of men 15+ in Karnataka have high blood sugar or take medicine (S46).

## Slide 3 - Six cases: citizens can read, not transact
- Presenter: Kevin Joseph
- Group A | Inclusive UHC and Digital Access | South Region Internship | Sources: merged register S01-S51 (research/source_register.csv)
- F1 No case offers a verified online route to enrol, check status or see a record.
- F2 Community programmes are digital on the staff side only (NCD portal, Shaili app, MTM portal).
- F3 Document burden sits with hospital schemes; heaviest for CMCHIS.   F5 Only NHM Tamil Nadu publishes grievance time limits.
- F7 Figures conflict: CMCHIS hospitals 2,168 vs 1,700; KASP 547 vs 597 (rechecked 17 Dec 2026).
- Matrix cells: 62 official, 16 secondary, 4 unverified, 3 not found, 5 conflict (90).
-  | Karnataka | Kerala | Tamil Nadu
- Hospitalisation assurance | AB-ArK: Aadhaar + PDS card at counter; hospital login only | KASP: kiosk in hospital; new registration not open | CMCHIS: VAO income certificate, ration card, Aadhaar; 6 tiles untested
- Community NCD programme | Gruha Arogya: rules only in news/social post; no order found | Amrutham Arogyam: 30+, free medicines incl. insulin to PHC | MTM: 18+ screening; doorstep medicines 45+; staff portal

Speaker notes: Kevin's individual output. Two benefit types x three states. 155 evidence rows, 45 sources (3-4 Dec, rechecked 17 Dec 2026). Mention the five-status taxonomy and that conflicts are shown, not resolved.

## Slide 4 - Five prioritised improvements
- Presenter: Sathyanarayana V (if available) / Kevin Joseph
- Group A | Inclusive UHC and Digital Access | South Region Internship | Sources: merged register S01-S51 (research/source_register.csv)
- # | Improvement | Responsible institution
- 1 | Publish Gruha Arogya order, handbook and follow-up rules | Health & FW Dept, Karnataka; NHM NCD cell
- 2 | One patient identifier from screening to referral and discharge | Health & FW Dept, Karnataka with SAST
- 3 | Patient-held screening and follow-up slip (print / SMS) | NHM Karnataka; ASHAs and CHOs
- 4 | Assisted-first follow-up: ASHA, AAM, 104 helpline | NHM Karnataka; AAM teams
- 5 | Citizen view of ArKID and cover; grievance receipt and time limit | SAST; Praja Seve iPGRS

Speaker notes: Present the proposed pathway and the ranking logic: I1 first because everything else needs published rules; I3 is the smallest change that makes continuity visible; I2 and I4 serve people with limited digital access. All effects are hypotheses.

## Slide 5 - Prototype: a source-linked navigator
- Presenter: Athul Krishna V K
- Group A | Inclusive UHC and Digital Access | South Region Internship | Sources: merged register S01-S51 (research/source_register.csv)
- 8 records: DF-01 to DF-06 (verified data feed) plus 2 Karnataka pathway records; every record shows sources and what is not confirmed.
- Pages: find help, current and proposed journey, referral checklist, six-case comparison, offline-first help routes, NFHS-6 indicators, sources.
- Safety: no diagnosis, readings, doses or hospital choice; 108 for emergencies.
- Data template for new records (data/data_template.csv).
- Tests (17 Dec 2026, run by the AI assistant): 20/20 automated tests passed; 6/6 synthetic walkthroughs passed. No real users.

Speaker notes: Athul presents the tool he started; the data, modules and tests were rebuilt for the diabetes pathway on Kevin Joseph's behalf. Demonstrate Find help with 'free diabetes medicines' and a clinical question to show the boundary message.

## Slide 6 - What we recommend and what happens next
- Presenter: Kevin Joseph
- Group A | Inclusive UHC and Digital Access | South Region Internship | Sources: merged register S01-S51 (research/source_register.csv)
- Three actions within reach
- 1. Publish the Gruha Arogya rules (I1; R1, R6).
- 2. Link the community record and the AB-ArK episode with one identifier (I3; R7).
- 3. A supervised, logged-in test of the online tiles before the tool claims they work (R10).
- Needs supervisor confirmation
- Reading of 'two selected benefits' as two benefit types; leader-row content drafted for an absent leader; CMCHIS helpline-hours conflict; G.O. 560 text; any real-user testing.
- Contributions
- Kevin Joseph: individual comparison (prepared with AI assistance); directed the group package as interim coordinator.
- Athul Krishna V K: starter prototype and UI.
- Sathyanarayana V: unavailable; to review the pathway material.
- AI assistant (Grok Bot): drafting, source checks, code and test runs on Kevin's instructions.
- Package: 18-page brief, 4-page pathway assessment, this deck, prototype, source register (51), contribution record.

Speaker notes: Close with the three most feasible actions, the open verifications for the supervisor, and the contribution statement. Mention that the leader and Athul have yet to review their entries.
