# Inclusive UHC and Digital Access: Diabetes Follow-up and Health Benefits in Karnataka, with Comparisons from Kerala and Tamil Nadu

Group A - South Region Internship | Consolidated brief (UHC access-improvement package)

Group members: Sathyanarayana V (assigned team leader, unavailable during this work), Kevin Joseph (member; interim project coordinator), Athul Krishna V K (prototype lead)

Internship period: [[Internship period - Kevin to fill]] | Supervisor: [[Supervisor name - Kevin to fill]]

Version: final draft for supervisor review, 17 December 2026 | Draft review: 18 December 2026 | Final submission due: 23 December 2026

Repository: https://github.com/somebeing2/uhc (branch kevin-project)

Preparation note: this brief and the package it describes were prepared by an AI assistant (Grok Bot) on behalf of Kevin Joseph, who set the direction, chose the schemes and criteria for his individual work, and is responsible for checking and submitting it. Every figure traces to a source ID in Annex A. Nothing was tested with real users.

## 1. Executive summary

**Question.** How can a person in a defined Karnataka setting move from recognising a health need to receiving care, using the benefits they are entitled to, completing referrals and continuing follow-up, including when digital access is difficult? Following the group task ("Use one care pathway in Karnataka as the main case. Examine access, referrals, benefit coverage and follow-up. Draw selected comparisons with Kerala and Tamil Nadu. Demonstrate a simple navigation tool."), this brief uses **diabetes follow-up** as the pathway, the example named in the leader's task.

**Why diabetes.** NFHS-6 (2023-24) finds that 22.3% of women and 26.1% of men aged 15 and above in Karnataka have high blood sugar or take medicine for it, up from 14.0% and 15.6% in NFHS-5; Kerala (28.9% and 31.9%) and Tamil Nadu (25.2% and 26.7%) are similar or higher (S46). Karnataka's NCD portal recorded 2,44,53,431 diabetes screenings and 19,76,704 diabetes diagnoses in 2024-25 (S06).

**Setting and benefits.** The setting is public primary care in Karnataka delivered through Ayushman Arogya Mandirs (AAMs), with household screening under Gruha Arogya Yojane, first launched in Kolar (S30). Two benefit types meet in this pathway and are compared across the three states, giving six cases: hospitalisation assurance (AB-ArK, KASP, CMCHIS) and community NCD programmes (Gruha Arogya, Amrutham Arogyam, Makkalai Thedi Maruthuvam). The comparison is Kevin Joseph's individual output: 15 identical criteria, 155 evidence rows and 45 public sources, rechecked on 17 December 2026.

**Main findings.**

1. A citizen can read about every scheme, but cannot transact online. No case offers a verified route to enrol, check status or see a record without help (F1).
2. The community programmes are digital on the staff side only: ASHAs, CHOs and Women Health Volunteers enter data into the NCD portal, the Shaili app and the MTM portal; the citizen sees none of it (F2).
3. In Karnataka the diabetes pathway is documented at both ends and not in the middle. Screening and hospital treatment are described; the follow-up interval, refill rule, referral criteria and the link between the community record and the AB-ArK hospital episode are not published (S08, S45; not found).
4. Gruha Arogya's eligibility rule (age 30 and above, 14 conditions) rests on a news report and a departmental social media post; no government order was located (S07, S08; secondary).
5. Official figures conflict inside schemes: CMCHIS gives 2,168 hospitals on its list on 17 December 2026 against 1,700 on its Salient Features page; KASP gives 547 hospitals on its home page against 597 in the Economic Review (S25, S40, S09, S31; conflict).

**Five prioritised improvements** (section 8), each with a responsible institution: (1) publish the Gruha Arogya order, handbook and follow-up rules; (2) one patient identifier that links the community record to the AB-ArK hospital episode; (3) a patient-held screening and follow-up slip; (4) an assisted-first follow-up channel; (5) a citizen view of AB-ArK card and cover with a grievance receipt and time limit.

**Prototype.** A Streamlit navigation tool with 8 source-linked records (DF-01 to DF-06 from Kevin Joseph's verified data feed, plus two Karnataka pathway records), current and proposed journey views, an administrative referral checklist, offline-first help routes and a data template. It never diagnoses, reads test results, gives doses or chooses a hospital. 20 automated tests and 6 synthetic walkthroughs passed on 17 December 2026.

**Evidence status.** Matrix cells: 62 Verified (official), 16 Verified (secondary), 4 Unverified, 3 Not found, 5 Conflict (90 cells). Merged source register: 42 Verified, 6 Needs confirmation, 3 Not located (51 sources).

## 2. Introduction, question and scope

The South Region Internship asks Group A for a "UHC access-improvement package: evidence brief; patient-journey map; benefit comparison; source-linked prototype; prioritised recommendations", submitted as "one 15- 20page consolidated brief, practical annexes, proper referencing a six-slide presentation and a contribution record" (task sheet, Group Projects rows 3 and 7). Each member has an individual task that feeds the package: the leader's pathway assessment with current and proposed journey maps and five prioritised improvements (row 5), Kevin Joseph's comparison of two health benefits across the three states (row 6), and Athul Krishna V K's navigation prototype (row 7).

The brief answers four sub-questions for the Karnataka diabetes pathway:

1. What does each step of the pathway look like, and who helps at each step?
2. Where do people fall out of the pathway or lose information (failure points)?
3. How do the benefits that pay for care compare across Karnataka, Kerala and Tamil Nadu, especially on eligibility, documents, application channels, assistance and grievance routes?
4. What would make the pathway easier to complete, especially for people with little digital access?

**Scope.** This is a desk review of public sources. It describes programme design (what rules and portals say) and, where published, programme outputs (screening volumes, coverage). It does not measure clinical outcomes, satisfaction or medicine availability, and no interview, survey or facility visit was carried out. The prototype is a demonstration built on public information; it is not a clinical tool.

## 3. Setting, pathway and benefits

**Pathway (decision DEC12).** The group originally drafted a maternal and newborn pathway in Raichur, comparing JSSK and JSY. On 17 December 2026 that draft was retired, and is kept only in git history, because the task sheet names diabetes follow-up as the example pathway and Kevin Joseph's accepted individual topic already traces the Karnataka diabetes pathway with a full evidence base. Using one evidence base for the individual and group outputs avoids two competing comparisons.

**Setting (DEC13).** Public primary care in Karnataka through AAMs, with household screening by ASHAs and Community Health Officers (CHOs) under Gruha Arogya Yojane. The programme was launched in Kolar and set to expand across the state (S30); a news report dates the pilot to 24 October 2024 and the statewide launch to 2 June 2025 (S08; secondary). No district-level NCD data were used, so the setting is defined by the programme route rather than by a district.

**Two benefits, six cases (DEC14).** The pathway crosses two benefit types. Community NCD programmes screen, diagnose and supply medicines; hospitalisation assurance schemes pay when complications need hospital care. Each state runs its own scheme of each type, so the comparison has six cases: KA-A AB-ArK, KL-A KASP, TN-A CMCHIS, KA-B Gruha Arogya Yojane, KL-B Amrutham Arogyam and TN-B Makkalai Thedi Maruthuvam (MTM). The three community programmes are not like-for-like: they differ in target age, delivery model and documentation. The comparison therefore describes what each scheme offers a citizen, not which state is more advanced.

## 4. Methods and evidence rules

**Sources.** Public sources only: scheme portals, government orders, departmental annual reports, state economic surveys and reviews, and the NFHS-6 State Fact Sheets. Secondary sources (news reports, a social media post, a non-official explainer) are used only where no official source was found, and every such statement is labelled.

**Five-status evidence taxonomy** (individual matrix): Verified (official); Verified (secondary); Unverified (stated, but the working status could not be observed); Not found (searched for in named pages and not found, which does not mean it does not exist); Conflict (official sources disagree; both figures are shown). A matrix cell takes the status of its evidence rows in this order: Conflict, then Unverified, then Not found (only if no row is verified), then Verified (secondary) if any row is secondary, otherwise Verified (official). The script that builds the prototype recomputes the cell statuses from the 155 evidence rows and reproduces the published counts exactly.

**Merged source register (DEC15).** S01-S45 keep their IDs from Kevin Joseph's individual register. S46-S51 are group-level additions: NFHS-6, the 108 emergency service pages for each state, the WHO record on Karnataka's online referral system, and the Karnataka 104 page, which did not load. The group uses three levels: Verified (official page opened), Needs confirmation (secondary or only partly opened), and Not located (not opened).

**Rechecks.** Sources were read on 3 and 4 December 2026. On 17 December 2026 the AI assistant re-opened the pages behind the open conflicts:

- CMCHIS: home, About, Salient Features, hospital list, procedure list, grievance and Government Orders pages.
- KASP: home, statistics and Malayalam scheme page.

It also searched again for a Gruha Arogya order. Two figures changed and are updated throughout: KASP hospitals 547 (was 546) and CMCHIS hospitals 2,168 (was 2,157). The Monday-to-Saturday helpline hours previously shown on CMCHIS pages were no longer displayed; closing that conflict is proposed after a browser check. The text of G.O.(Ms) No. 560 (CMCHIS income limit) could not be read: Tamil OCR was installed, but the PDF was not reachable by a text fetch. The figure therefore rests on the order's listing title and the eligibility page (S28, S15). Fourteen of the 23 open verification items were not re-opened on 17 December; their 4 December outcome stands.

**Observation-only rule.** No portal was used with a login and no form was submitted. A tile or portal that was visible but not tested is marked Unverified.

**Use of AI.** An AI assistant (Grok Bot) retrieved and read the sources, drafted the matrix, report, maps, this brief and the code, and ran the tests, working on Kevin Joseph's instructions. Kevin set the scope, schemes and criteria and is responsible for checking and submitting the work. The individual claims audit lists all 74 statistics, dates and rules with a suggested status prefilled by the assistant; the column for Kevin's own check is deliberately left blank for him to complete.

## 5. Evidence brief

### 5.1 The burden: diabetes and blood pressure in the three states

| Indicator (%), adults 15+ | Karnataka | Kerala | Tamil Nadu |
|---|---|---|---|
| Blood sugar high or very high (>140 mg/dl) or taking medicine - women 15+ | 22.3 (urban 25.8, rural 20.0; NFHS-5 14.0) | 28.9 (urban 29.5, rural 28.2; NFHS-5 24.8) | 25.2 (urban 27.9, rural 23.0; NFHS-5 20.7) |
| Blood sugar high or very high (>140 mg/dl) or taking medicine - men 15+ | 26.1 (urban 29.7, rural 23.9; NFHS-5 15.6) | 31.9 (urban 33.5, rural 30.4; NFHS-5 27.0) | 26.7 (urban 28.4, rural 25.3; NFHS-5 22.1) |
| Elevated blood pressure or taking medicine - women 15+ | 25.1 (urban 27.8, rural 23.3; NFHS-5 25.0) | 31.9 (urban 31.9, rural 31.9; NFHS-5 30.9) | 24.2 (urban 27.1, rural 22.0; NFHS-5 24.8) |
| Elevated blood pressure or taking medicine - men 15+ | 28.2 (urban 32.4, rural 25.7; NFHS-5 26.9) | 36.6 (urban 37.2, rural 36.1; NFHS-5 32.8) | 28.2 (urban 29.6, rural 27.0; NFHS-5 30.2) |

Table 1. Source: S46, NFHS-6 State Fact Sheets 2023-24 (Verified); indicators 80, 83, 86 and 89. NFHS-5 totals as printed in the NFHS-6 sheets.

Three points matter for the pathway. First, high blood sugar is common among adults in all three states, and the NFHS-6 shares are well above the NFHS-5 values printed in the same fact sheets (Karnataka women 22.3% against 14.0%; men 26.1% against 15.6%). Second, urban shares are higher than rural shares in Karnataka (women 25.8% urban, 20.0% rural), but the rural share is still about one in five. Third, about a quarter of Karnataka adults have elevated blood pressure or take medicine for it (women 25.1%, men 28.2%), so a diabetes pathway in practice serves many people with both conditions.

### 5.2 What the programmes say they do

**Karnataka community programme (Gruha Arogya Yojane).**

- What is officially confirmed: the programme exists and its volumes are published. The Economic Survey 2025-26 reports 62,37,026 people screened between August and December 2025, with 3,65,193 hypertension and 2,63,970 diabetes cases identified (S29). Karnataka has 31 district NCD clinics and 347 CHC NCD clinics, and its NCD portal recorded 2,44,47,965 hypertension and 2,44,53,431 diabetes screenings in 2024-25 (S06).
- What rests on secondary sources: the target group (everyone aged 30 and above, with anaemia screening for ages 19 to 29) and the 14 conditions come from a news report (S08), partly echoed by a departmental social media post (S07).
- What was not found: a government order (none on the Commissionerate's order listing, S45), an application or document requirement, a citizen channel and a scheme-specific grievance route (S08; not found).

**Karnataka hospitalisation assurance (AB-ArK).** AB-ArK is an integrated scheme in assurance mode under G.O. HFW 69 CGE 2018 dated 15 November 2018 (S02).

- Eligibility: households eligible under the National Food Security Act, including SECC and RSBY households. Other patients pay 30% co-payment up to Rs 1.5 lakh (S02).
- Cover: up to Rs 5 lakh per family per year across 1,650 packages, of which 1,614 are itemised on the page (S02).
- Enrolment: a citizen shows Aadhaar and a PDS card at a public health institution (S05). Staff run e-KYC and issue the ArKID for Rs 10 at the institution, or Rs 35 at a Common Service Centre (S01, S02).
- Referral: referral to an empanelled private hospital requires Aadhaar authentication (S01).
- Help: the SAST helpline 1800 425 8330 and Arogya Mitra 1800 425 2646 (S04).
- Not found: a citizen page to check the card, the remaining cover or a claim (S01).

**Kerala.**

- KASP (run by the State Health Agency since 1 July 2020, S37):
  - Eligibility and enrolment: covers households on the 2018-19 RSBY/CHIS lists, SECC 2011 weaker sections and families with a central letter. New registration outside these lists has not started (S10, S38). Cards are issued at kiosks in empanelled hospitals against Aadhaar and a ration card (S38).
  - Help: helpline 1056 and the SHA phone 0471-4063121 (S09).
  - Conflict: its beneficiary figures disagree (about 64 lakh on the scheme pages against 78,83,794 on the statistics counter, S42, S09; conflict).
- Amrutham Arogyam: screens everyone above 30 across 5,415 sub-centres (S31) and gives free medicines, including insulin, up to PHC level (S12). Its main programme note dates from January 2020 (S12). Staff record data in the eHealth NCD module, and ASHAs use the Shaili app (S13, S31).

**Tamil Nadu.**

- CMCHIS (launched in July 2009, S16):
  - Eligibility and documents: families with annual income below Rs 1,20,000 and a ration card listing every member. They need an income certificate from the Village Administrative Officer and Aadhaar for all members, and apply at the District Collector's Office (S15). This is the heaviest document set in the comparison.
  - Online and grievance: six online tiles are visible but untested (S16), and the Grievance Portal reads "Coming Soon" (S18).
- MTM (G.O. 340 of 2021 and G.O. 29 of 2024, S21, S22):
  - Screening and medicines: screens adults 18 and above for 10 conditions and delivers medicines at the doorstep to registered patients aged 45 and above or with poor mobility (S21).
  - Records: Women Health Volunteers enter visits in the MTM portal daily (S21, S22).
  - Coverage gap: an evaluation found hypertension coverage of 61.5% in urban areas against 82.9% in rural areas (S24).
  - Grievance: NHM Tamil Nadu's grievance guideline sets resolution within 7 days at facility level, escalating to district and then state level (S34).

## 6. Patient-journey map: current state

Figure 1 traces the Karnataka pathway from household screening to hospital treatment and return. For each step, the table that follows shows who helps in person, what the citizen can do digitally and what staff record digitally.

![Figure 1. Current Karnataka diabetes follow-up pathway (constructed from the evidence matrix; each step carries its source ID and status).](docs/maps/fig8_KA_diabetes_pathway_current.png)

| Step | Name | Who helps in person | Citizen digital access | Staff digital access | Evidence status | Sources |
|---|---|---|---|---|---|---|
| P1 | Screening at home | ASHA, CHO | None found; visit initiated by the health system | ASHA and CHO screening | Verified (secondary) / Not found | S07;S08;S29;S30 |
| P2 | Recording and diagnosis | CHO, PHCO | None found; result may be told at the visit | NCD portal record | Verified (official) for volumes; secondary for steps | S06;S08 |
| P3 | Free medicines at AAM | AAM staff | None found | Not described | Verified (secondary) | S08 |
| P4 | Routine follow-up | ASHA, AAM staff | None found: no booking, refill or record view | Follow-up implied; portal content not described | Not found | S08;S45 |
| P5 | Complication and referral | Doctor at AAM or PHC | None found | Not described | Verified (official) | S06 |
| P6 | Hospital treatment under AB-ArK | Enrolment staff, Arogya Mitra | ArKID card only; no status or cover view | AB-ArK IT portal used by hospital staff | Verified (official) / Not found | S01;S02;S04;S05 |
| P7 | Discharge and return to AAM | AAM staff, ASHA | None found | Link between hospital episode and NCD record not described | Not found | S08;S44 |

Table 2. Current pathway (data/pathway.csv).

The map shows a pathway that is documented at both ends and not in the middle. Steps 1 to 3 rest largely on secondary sources for their rules, though screening volumes are official. Step 4 (routine follow-up) has no published rules at all. At steps 5 and 6 the citizen enters a hospitalisation scheme with a digital back office but no citizen view. At step 7 no source describes how the hospital episode is communicated back to the AAM.

## 7. Failure points

| ID | Step | Failure point | Evidence | Sources | Status |
|---|---|---|---|---|---|
| FP1 | P1 Screening at home | Who is covered and how to ask for a visit is not officially published | Age 30+ and 14 conditions only in a news report and a social media post; no order on the Commissionerate listing | S07;S08;S45 | Verified (secondary) / Not found |
| FP2 | P2 Recording and diagnosis | The patient receives no record of the screening result or next date | CHO enters data in the NCD portal; no printed or digital record for the patient described | S06;S08 | Not found |
| FP3 | P4 Routine follow-up | Follow-up interval, medicine refill rule and referral criteria are not published | Sources say progress is monitored and medicines are free at the AAM, but give no rules | S08;S45 | Not found |
| FP4 | P5-P7 Referral, hospital, discharge | No link between the community record and the AB-ArK hospital episode; discharge handover to the AAM not described | AB-ArK uses Aadhaar and the ArKID; screening needs no identity; no source describes the link | S01;S08 | Not found |
| FP5 | P6 Hospital treatment | Citizen cannot check card, remaining cover or claim; grievance status not visible | Hospital login only on the AB-ArK portal; state iPGRS is general, no scheme-specific route | S01;S35 | Not found |

Table 3. Failure points.

The common thread is information that exists but does not reach the citizen. The NCD portal holds the screening record, and AB-ArK's IT portal holds the hospital episode, but the patient holds neither. A person with limited digital access is not disadvantaged by a missing app; there is no citizen channel for anyone. Their disadvantage is that the assisted routes (ASHA, AAM, helplines) are the only way to learn what the published rules would otherwise say.

## 8. Proposed journey and five prioritised improvements

Figure 2 shows the same seven steps with the proposed changes. Nothing in it is current practice.

![Figure 2. Proposed Karnataka diabetes follow-up pathway (proposal; each change is linked to an improvement I1-I5 and to a recommendation R1-R10).](docs/maps/fig9_KA_diabetes_pathway_proposed.png)

| Rank | ID | Improvement | Addresses | Responsible institution | Links | Expected effect (hypothesis) |
|---|---|---|---|---|---|---|
| 1 | I1 | Publish the Gruha Arogya government order, handbook and follow-up rules (target group, conditions, re-screening interval, refill rule, referral criteria) | FP1, FP3 | Health and Family Welfare Department, Karnataka (Commissionerate) | R1, R6 | Rules move from secondary to official; patients and AAM staff share one reference; the pathway becomes auditable |
| 2 | I3 | Use one patient identifier from screening onwards and carry it on the referral slip and the discharge summary, linking the NCD record and the AB-ArK episode | FP4 | Health and Family Welfare Department, Karnataka, with Suvarna Arogya Suraksha Trust (SAST) | R7 | Continuity becomes visible; the AAM learns about admissions and discharges |
| 3 | I2 | Give every screened person a patient-held slip (printed; SMS where a phone is available) with the result category, the AAM to visit and the next date | FP2, FP3 | NHM Karnataka (NCD programme) | R6 | Patients know their next step without a portal; works for people with no internet |
| 4 | I4 | Make follow-up assisted-first: ASHA and AAM as the first route, with the state helpline (104) and scheme helplines listed for questions; add a citizen view of next date and medicines only after the rules exist | FP3, FP5 | NHM Karnataka and AAM teams | R6, R10 | Fewer missed follow-ups among people who cannot use apps (to be tested) |
| 5 | I5 | Add a citizen view of the ArKID and remaining family cover to the AB-ArK portal, and give every complaint a receipt, status and time limit | FP5 | Suvarna Arogya Suraksha Trust (SAST) | R3, R8 | Fewer counter queries; complaints can be tracked |

Table 4. Five prioritised improvements with responsible institutions.

The improvements are ranked by two tests: how directly they close the gap in the middle of the pathway, and whether they can be done without a new platform. I1 comes first because the other four depend on published rules. I3 comes second because it is the smallest change that makes continuity visible. I2 and I4 serve people with limited digital access directly. I5 builds on the identity checks AB-ArK already runs. Expected effects are hypotheses, not measured results.

## 9. Benefit comparison across Karnataka, Kerala and Tamil Nadu

The full matrix (15 criteria by 6 cases) is in Kevin Joseph's individual workbook and in data/benefit_comparison.csv. The table below summarises the five criteria the task sheet names: eligibility, documents, application channels, assistance and grievance routes. Annex B gives the cell status counts.

| Case | Eligibility | Documents | Application channels | Assistance (offline) | Grievance routes |
|---|---|---|---|---|---|
| KA-A AB-ArK | Resident of Karnataka and 'Eligible Household' under the National Food Security Act 2013, including SECC and RSBY beneficiaries [S02] / General... (Verified (official)) | Aadhaar card and PDS (food) card produced at the Public Health Institution (PHI) [S05] / Single-incident treatment possible on producing Aadhaar... (Verified (official)) | One-time enrolment at any PHI on first visit, through the scheme IT portal [S02] / Card at enrolment centre for Rs 10; at Common Service Centres,... (Verified (official)) | Enrolment staff at PHIs perform e-KYC and issue the ArKID; district coordinators listed [S01] (Verified (official)) | SAST helpline 1800 425 8330; Arogya Mitra 1800 425 2646; vigilance officer and State Appellate Authority listed [S04] / CPGRAMS grievance link in... (Verified (official)) |
| KL-A KASP | Holders of a valid RSBY/CHIS card for 2018-19; SECC 2011 weaker sections; families with direct central government letters [S10] / Covers the... (Conflict) | Aadhaar card and ration card must be provided to obtain the AB PMJAY-KASP ID card [S38] / Application at KASP kiosks in empanelled government and... (Verified (official)) | Applications at Karunya/KASP kiosks in empanelled hospitals; a deadline was not found in the public sources checked (S10) [S10] (Verified (official)) | Hospital kiosk staff assist applicants; helpline 1056 and 0471-4063121 [S09] (Verified (official)) | Helpline 1056, SHA phone and email, and CGRMS portal linked [S09] / Malayalam FAQ directs complaints about non-working hospital counters to the... (Verified (official)) |
| TN-A CMCHIS | Tamil Nadu resident; annual family income below Rs 1,20,000; valid family ration card [S15] / Family members: spouse, children and dependent... (Verified (secondary)) | Income certificate from the Village Administrative Officer; family ration card; Aadhaar card [S15] / Passport photograph, mobile number and... (Verified (secondary)) | Visit the card-issuing centre at the District Collector's Office [S15] / Online application: select category, enter ration card number, verify... (Verified (secondary)) | Enrolment centre staff at government, district and medical college hospitals assist applicants [S20; secondary] / Helplines 1800 425 3993,... (Verified (secondary)) | Helplines on the grievance page and home page (Mon-Sat 10 AM to 6 PM) while the About and Salient Features pages state 24-hour support [S18, S19,... (Conflict) |
| KA-B Gruha Arogya Yojane | All people aged 30 and above; anaemia screening for ages 19 to 29 [S08; secondary] / 14 disorders: hypertension, diabetes, oral, breast and... (Verified (secondary)) | An application form or document set was not found in the public sources checked; screening is offered at the household [S08; Not found] (Not found) | Door-to-door screening by ASHAs with CHOs/PHCOs at Ayushman Arogya Mandirs; a citizen application was not found in the public sources checked... (Verified (secondary)) | ASHA community mobilisation; AAM staff conduct screening and counselling [S08; secondary] (Verified (secondary)) | A Gruha Arogya-specific grievance route was not found in the public sources checked [S08; Not found] / State iPGRS platform accepts grievances... (Verified (official)) |
| KL-B Amrutham Arogyam | Population above 30 screened for NCDs irrespective of disease status; free medicines for all detected [S12] / Entire state, all districts, 5,415... (Verified (official)) | Enrolment documents were not found in the public sources checked; treatment card and patient pass book used under IHCI [S13; Unverified] (Unverified) | Walk-in at NCD clinics from sub-centre to district hospital; ASHA house visits under population-based screening [S12] (Verified (official)) | ASHA volunteers and clinic staff; camp-based and home-based screening [S12] (Verified (official)) | Grievances page names a nodal officer (Director Finance, NHM) with phone numbers and email [S36] / Process and response timelines not documented... (Verified (official)) |
| TN-B Makkalai Thedi Maruthuvam (MTM) | Population-based screening for ages 18 and above for 10 conditions including hypertension and diabetes [S21] / Home delivery of hypertension and... (Verified (official)) | Beneficiaries are line-listed and brought under the Population Health Registry; a citizen application was not found in the public sources checked... (Verified (official)) | Doorstep visits by Women Health Volunteers and field teams; a citizen application was not found in the public sources checked [S21] (Verified (official)) | Field team includes WHV, MLHP, Village Health Nurse, health inspectors, palliative nurse and physiotherapist; mobile outreach vehicle per block [S21] (Verified (official)) | An MTM-specific grievance route was not found in the public sources checked [S23; Not found] / State 104 health helpline accepts complaints and... (Verified (official)) |

Table 5. Six-case comparison on the five criteria named in the task sheet (findings shortened; full text with source IDs in data/benefit_comparison.csv).

**What the comparison shows.**

- F1: information is published everywhere; transactions are not.
- F2: community programmes hold digital records on the staff side.
- F3: the document burden sits with the hospitalisation schemes and is heaviest for CMCHIS.
- F4: identity dependency is highest in AB-ArK.
- F5: grievance routes exist but their visibility is uneven; only the NHM Tamil Nadu guideline publishes time limits.
- F6: how current the information is varies from a 2026 site footer (AB-ArK) to a January 2020 programme note (Amrutham Arogyam).
- F7: official figures conflict within CMCHIS and KASP.
- F8: programme design limits like-for-like comparison of the community programmes.

**Selected comparisons for Karnataka.** Kerala's Amrutham Arogyam publishes its target group, delivery points and free medicines on official pages, while Gruha Arogya's equivalents rest on secondary sources. Tamil Nadu's MTM publishes government orders and an evaluation with coverage figures. Both suggest that Karnataka could make its community programme auditable by publishing its rules. Tamil Nadu's grievance guideline (S34) is the only published model with time limits, and recommendation R8 builds on it.

## 10. Digital access and assisted routes

For a person with little or no internet access, the routes that work in all six cases are in person and by phone:

- the ASHA or Women Health Volunteer at home;
- the AAM, NCD clinic or hospital kiosk;
- the scheme helplines (SAST 1800 425 8330, KASP 1056, CMCHIS 1800 425 3993, and 104 in Tamil Nadu and Karnataka (S04, S09, S40, S33, S35)).

The prototype therefore defaults to an offline-first view that lists in-person and phone routes before online ones. The assessment of digital channels is strict. Visible but untested online functions (the CMCHIS tiles, the KASP beneficiary and CGRMS portals) are Unverified, and no citizen self-service route was verified in any case. Recommendation R10 proposes a supervised, logged-in test.

## 11. Prototype

The prototype (app.py, Streamlit) turns the verified information into a small searchable tool, as the prototype task asks: "Convert the group's verified information into a small searchable tool. Include service and benefit information, referral guidance and official source links. Test with synthetic examples."

- **Records (8).** DF-01 to DF-06 from Kevin Joseph's data feed, where only official fields are filled and every unverified field reads "to be confirmed". NR-07 (follow-up and medicines after diagnosis) and NR-08 (referral, hospital treatment and return home) are built from the evidence rows.
- **Pages.**
  - Find help: keyword search with a clinical-boundary message.
  - Patient journey: current and proposed views.
  - Referral checklist: administrative steps after a doctor's referral; the tool never chooses where to go.
  - Benefit comparison: six cases, with status counts.
  - Get help: offline-first routes.
  - Indicators: NFHS-6.
  - Sources and method.
- **Data template.** data/data_template.csv has the same columns as the records, with a short guide in docs/data_template.md, so the team can add records under the same rules.
- **Safety.** The tool gives service and benefit information only. It shows a boundary message for clinical questions (readings, doses, symptoms, "which hospital") and gives 108 for emergencies (S47, S48, S49).

| ID | Record | State | Stage | Status | Sources |
|---|---|---|---|---|---|
| DF-01 | Hospital treatment cover in Karnataka (AB-ArK) | Karnataka | P6 Hospital treatment | Verified (official) | S01;S02;S04;S05 |
| DF-02 | Hospital treatment cover in Kerala (KASP) | Kerala | P6 Hospital treatment (comparison state) | Verified (official) | S09;S10;S38;S42;S43 |
| DF-03 | Hospital treatment cover in Tamil Nadu (CMCHIS) | Tamil Nadu | P6 Hospital treatment (comparison state) | Verified (official) | S15;S16;S18;S19;S20;S40 |
| DF-04 | Diabetes and BP screening at home in Karnataka (Gruha Arogya) | Karnataka | P1 Screening at home | Partly verified | S06;S08;S29;S35 |
| DF-05 | NCD screening and free medicines in Kerala (Amrutham Arogyam) | Kerala | P1-P4 Screening and follow-up (comparison state) | Verified (official) | S12;S13;S31;S32;S36 |
| DF-06 | Doorstep NCD care in Tamil Nadu (Makkalai Thedi Maruthuvam) | Tamil Nadu | P1-P4 Screening and follow-up (comparison state) | Verified (official) | S21;S22;S23;S33;S34 |
| NR-07 | After diagnosis in Karnataka: follow-up and medicines (what is and is not published) | Karnataka | P3-P4 Diagnosis and routine follow-up | Partly verified | S06;S08;S35;S45 |
| NR-08 | Referral to hospital and return home in Karnataka (AB-ArK) | Karnataka | P5-P7 Referral, hospital treatment and return | Verified (official) | S01;S02;S04;S05;S06;S08 |

Table 6. Navigation records in the prototype.

## 12. Testing

The AI assistant ran all testing on Kevin Joseph's behalf on 17 December 2026; Kevin is to review the results. The tests were automated tests (pytest) and six synthetic walkthroughs; no real users were involved. Any test with real users needs supervisor and, where required, ethics approval first.

| Test | Synthetic scenario | Records returned | Result |
|---|---|---|---|
| T1 | Adult screened at home in Karnataka wants to know where to get diabetes medicines | DF-04, NR-07, NR-08 | PASS |
| T2 | Family member asks what to carry for hospital treatment in Karnataka | DF-01, NR-08 | PASS |
| T3 | Tamil Nadu resident asks about income proof for hospital cover | DF-03 | PASS |
| T4 | Kerala patient wants to complain | DF-02, DF-05 | PASS |
| T5 | Person asks a clinical question | NR-08, DF-01, DF-04 | PASS |
| T6 | Person with no smartphone in Karnataka | DF-04, DF-01, NR-08 | PASS |

Table 7. Synthetic walkthroughs (research/testing_log.md), run by the AI assistant on Kevin Joseph's behalf on 17 Dec 2026.

Automated tests: 20 passed (data integrity, module logic and a headless run of every app page). They check, among other things, that:

- every cited source ID exists in the register;
- the prototype's cell statuses reproduce the matrix counts (62/16/4/3/5);
- no maternal or synthetic leftovers remain;
- the data template has the same columns as the records.

## 13. Prioritised recommendations

The five improvements in section 8 are the group's priorities for the Karnataka pathway. They draw on ten recommendations in Kevin Joseph's individual report, listed here with the institution that could act.

| ID | Recommendation | Finding | Institution that could act | Expected effect (hypothesis) |
|---|---|---|---|---|
| R1 | Publish the Gruha Arogya order, handbook and screening protocol on the Commissionerate site | F3, F6, L5 | Health and Family Welfare Department, Karnataka | Age threshold and disease list move from secondary to official |
| R2 | Publish one dated CMCHIS package and hospital master | F7 | TNHSP and CMCHIS project office | The procedure and hospital figures converge |
| R3 | Add a citizen view of the ArKID and remaining family cover to the AB-ArK portal | F1, F4 | SAST, Karnataka | Citizens can check cover before travelling |
| R4 | Show KASP registration status and grievance tracking on the linked CGRMS portal | F1, F5 | State Health Agency, Kerala | Applicants see where a card or complaint stands |
| R5 | Publish a beneficiary definition note reconciling about 64 lakh with 78,83,794 | F7 | State Health Agency, Kerala | One beneficiary figure with a date and definition |
| R6 | Publish Gruha Arogya follow-up rules: re-screening interval, refill rule, referral criteria | F3, ch. 7 | Health Department and NHM, Karnataka | Patients and AAM staff know what to expect |
| R7 | Create a diabetes patient card or identifier linking Gruha Arogya and AB-ArK records | F2, ch. 7 | Health Department, Karnataka and SAST | One reference follows the patient |
| R8 | Adopt a published grievance service standard on the NHM Tamil Nadu model | F5 | All six scheme agencies | Receipt, status and time limit for every complaint |
| R9 | Add a what-to-bring checklist and document guidance to the CMCHIS online tiles | F3 | TNHSP | Fewer incomplete applications |
| R10 | Run a supervised, logged-in test of the CMCHIS tiles and the NHA portals | F1, F2 | Group A, with supervisor approval | Unverified functions become evidence |

Table 8. Recommendations from Kevin Joseph's individual report (Table 8 there).

## 14. Limitations and information gaps

- **Desk review only.** There were no interviews, surveys or facility visits, and no portal was used with a login. Working status is recorded only where a page displayed it.
- **Secondary evidence for Gruha Arogya.** Thirteen of its 26 evidence rows rest on a news report or a social media post, including the age threshold and disease list. Any conclusion about who the programme reaches should be read with that limit.
- **Unresolved items.** 23 verification items remain open (20 still open, 1 partly closed, 1 closed as a conflict, 1 new as of 4 December; 9 re-examined on 17 December). Five matrix cells are conflicts. The G.O. 560 order text is unread. Annex D lists the gaps.
- **Design, not outcomes.** The brief cannot say whether medicines are available, whether referrals are timely, or whether patients are satisfied.
- **Pathway assessment.** The leader's part of the work (pathway assessment, maps and improvements) was drafted by the AI assistant on Kevin Joseph's behalf because the leader was unavailable. It has not yet been reviewed by Sathyanarayana V.

## 15. Contributions and AI disclosure

| Member | Task-sheet assignment | Actual contribution | Review |
|---|---|---|---|
| Kevin Joseph | Individual Work row 6: Digital access to health benefits - six-case comparison matrix; workflow maps; recommendations | Set the brief, chose the schemes and comparison criteria, supplied corrections and decides what is submitted (per his internal work log). Took on coordination of Group A while the leader was unavailable and directed the AI assistant to complete the group package. | Self-reported; for supervisor review |
| AI assistant (Grok Bot), working on Kevin Joseph's instructions | - | Individual: drafted the six-case comparison matrix (155 evidence rows, 90 cells, 45 sources), the 35-page report with 8 workflow maps, recommendations R1-R10, data feed DF-01 to DF-06 and claims audit (3-4 Dec 2026); rechecked sources and prefilled the claims audit (17 Dec 2026). Group: merged source register; current and proposed journey maps; five ranked improvements; consolidated brief; slides; prototype restructuring (data, modules, tests); ran the synthetic tests; handover note and manifest. | For Kevin Joseph to review |
| Sathyanarayana V | Individual Work row 5: UHC service access and continuity - 3-4-page assessment; current and proposed journey maps; five prioritised improvements | No contribution recorded in the repository or in the files received during this work; he was unavailable. | Pending his review |
| Athul Krishna V K | Individual Work row 7: Health-service navigation prototype - working prototype with 6-10 records; test log; data template; short technical handover note | Authored the starter Streamlit app (app.py page structure and styling), starter data CSVs, empty module files and research/evidence_brief.md (initial commit 16f1392). | Pending his review |

Group approval alone does not establish individual completion (task sheet, Schedule row 22). Each member's contribution is therefore stated separately above, and Athul Krishna V K and Sathyanarayana V have yet to review their entries.

## 16. References

Each entry ends with its source ID and its status in the merged register (research/source_register.csv).

Government of Karnataka (Arogya Karnataka portal, NIC). (Last updated 01-10-2026 (site footer)). Arogya Karnataka Scheme - About Scheme. https://arogya.karnataka.gov.in/Forms/Aboutus.aspx (accessed 2026-12-04). [S01; Verified]

Government of Karnataka. (n.d.). Health - Ayushman Bharat Arogya Karnataka (state portal page). https://karnataka.gov.in/new-page/health/en (accessed 2026-12-04). [S02; Verified]

Suvarna Arogya Suraksha Trust, Government of Karnataka. (Undated (news items dated October 2026)). Suvarna Arogya Suraksha Trust (SAST) - home page. https://sast.karnataka.gov.in/sast/ (accessed 2026-12-04). [S03; Verified]

Suvarna Arogya Suraksha Trust, Government of Karnataka. (n.d.). SAST - Contact Us. https://sast.karnataka.gov.in/sast/index.php/contact-us1 (accessed 2026-12-04). [S04; Verified]

Bidar Institute of Medical Sciences, Government of Karnataka. (n.d.). Ayushman Bharat Arogya Karnataka Scheme (AB-ARK) - institute page. https://bimsbidar.karnataka.gov.in/info-2/Ayushman+Bharat+Arogya+Karnataka+Scheme+(AB-ARK)/en (accessed 2026-12-04). [S05; Verified]

Commissionerate of Health and Family Welfare Services, Government of Karnataka. (April 2024 to January 2025). Health and Family Welfare Services Annual Report 2024-25. https://hfwcom.karnataka.gov.in/storage/pdf-files/AnnualreportJanuaryendEng2024-25.pdf (accessed 2026-12-04). [S06; Verified]

DHFW Karnataka (official X account). (2025 (post date not displayed to the...). Department of Health and Family Welfare Karnataka - post on Gruha Arogya (14 NCDs). https://x.com/DHFWKA/status/1929524062197633481 (accessed 2026-12-04). [S07; Needs confirmation]

Deccan Herald. (02-06-2025). Gruha Arogya Yojane expands in reach and scope, will cover 14 disorders across Karnataka. https://www.deccanherald.com/india/karnataka/gruha-arogya-yojane-expands-in-reach-and-scope-will-cover-14-disorders-across-karnataka-3568159 (accessed 2026-12-04). [S08; Needs confirmation]

State Health Agency, Government of Kerala. (Banner dated 31-08-2026; accessed...). State Health Agency Kerala - home page (KASP). https://sha.kerala.gov.in/ (accessed 2026-12-17). [S09; Verified]

Health Department, Government of Kerala (Kerala Health Portal). (15-06-2025). Karunya Arogya Suraksha Padhathi - scheme summary (Kerala Health Portal). https://health.kerala.gov.in/financialaiditemPDF/eyJpdiI6InVXQ2JsT1NpZldNTHV4L1ZvZG83Nnc9PSIsInZhbHVlIjoibDRpZ090ZDlibS9mOTYxT2RLSkp4dz09IiwibWFjIjoiNTNmNGViMzllNTk1NDA5ZDRmYWExZTEyZmI4ZDM3MDk0NzdhMzFmODRjZTc3MDE3ZTY3ZmMzNjg3ZjcwZmI3YiIsInRhZyI6IiJ9 (accessed 2026-12-04). [S10; Verified]

State Health Agency, Government of Kerala. (Up to October 2026). Beneficiary Enrollment statistics (district-wise). https://sha.kerala.gov.in/?page_id=3022&lang=en (accessed 2026-12-17). [S11; Verified]

Directorate of Health Services, Government of Kerala. (January 2020). Non Communicable Diseases Control Program (Amrutham Arogyam) - programme note. https://dhs.kerala.gov.in/wp-content/uploads/2021/01/NCD_-English-note-Latest-January-2020.pdf (accessed 2026-12-04). [S12; Verified]

Health and Family Welfare Department, Government of Kerala. (30-06-2020 (document date)). Non Communicable Disease Prevention and Control - bulletin. https://dhs.kerala.gov.in/wp-content/uploads/2021/01/NCD-BULLETIN-latest-January-2021.pdf (accessed 2026-12-04). [S13; Verified]

Arogyakeralam (National Health Mission Kerala). (23-03-2020). NCD - Non Communicable Diseases Control Programme (Arogyakeralam). https://arogyakeralam.gov.in/2020/03/23/ncd-non-communicable-diseases-control-programme/ (accessed 2026-12-04). [S14; Verified]

Chief Minister's Comprehensive Health Insurance Scheme, Government of Tamil Nadu. (Undated (cites G.O. dated 16-12-2021)). Eligibility Requirements for CMCHIS. https://www.cmchistn.com/eligibility (accessed 2026-12-04). [S15; Verified]

Chief Minister's Comprehensive Health Insurance Scheme, Government of Tamil Nadu. (News items dated 25-09-2026 and...). CMCHIS - home page. https://www.cmchistn.com/ (accessed 2026-12-17). [S16; Verified]

Chief Minister's Comprehensive Health Insurance Scheme, Government of Tamil Nadu. (n.d.). CMCHIS - How to Enroll. https://www.cmchistn.com/enrollment/how-to-enroll (accessed 2026-12-04). [S17; Verified]

Chief Minister's Comprehensive Health Insurance Scheme, Government of Tamil Nadu. (n.d.). CMCHIS - Grievance Portal. https://www.cmchistn.com/administrators/grievance (accessed 2026-12-17). [S18; Verified]

Chief Minister's Comprehensive Health Insurance Scheme, Government of Tamil Nadu. (n.d.). CMCHIS - About. https://www.cmchistn.com/about (accessed 2026-12-17). [S19; Verified]

Vikaspedia (Government of India platform). (n.d.). Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) of Tamil Nadu. https://schemes.vikaspedia.in/viewcontent/schemesall/state-specific-schemes/welfare-schemes-of-tamil-nadu/chief-minister-s-comprehensive-health-insurance-scheme-cmchis-of-tamil-nadu?lgn=en (accessed 2026-12-04). [S20; Needs confirmation]

Health and Family Welfare Department, Government of Tamil Nadu. (03-08-2021). G.O.(Ms) No. 340 - Implementation of Makkalai Thedi Maruthuvam. https://cms.tn.gov.in/cms_migrated/document/GO/hfw_e_340_2021.pdf (accessed 2026-12-04). [S21; Verified]

Health and Family Welfare Department, Government of Tamil Nadu. (02-02-2024). G.O.(Ms) No. 29 - Strengthening Makkalai Thedi Maruthuvam. https://tnhsp.org/images/GO/TNHSRP/MTM-Go(Ms)No29Date02.02.240.pdf (accessed 2026-12-04). [S22; Verified]

National Health Mission, Tamil Nadu. (n.d.). Makkalai Thedi Maruthuvam (MTM) - programme page. https://nhm.tn.gov.in/makkalaithedimaruthuvam-mtm/ (accessed 2026-12-04). [S23; Verified]

State Planning Commission, Government of Tamil Nadu. (2023). Evaluation of Non-Communicable Disease Cascade Care under Makkalai Thedi Maruthuvam. https://spc.tn.gov.in/wp-content/uploads/M_T_M.pdf (accessed 2026-12-04). [S24; Verified]

Chief Minister's Comprehensive Health Insurance Scheme, Government of Tamil Nadu. (n.d.). CMCHIS Empanelled Hospital List. https://www.cmchistn.com/empanelment/hospital-list (accessed 2026-12-17). [S25; Verified]

National Health Authority, Government of India. (n.d.). PM-JAY Beneficiary Portal - Check Eligibility. https://beneficiary.nha.gov.in/check-eligibility (accessed 2026-12-04). [S26; Not located]

Suvarna Arogya Suraksha Trust, Government of Karnataka. (n.d.). AB PMJAY - CM's ArK Scheme (package and coverage page). https://sast.karnataka.gov.in/sast/scheme-ab-ark (accessed 2026-12-04). [S27; Not located]

Chief Minister's Comprehensive Health Insurance Scheme, Government of Tamil Nadu. (Listing dated 03-12-2026; orders...). CMCHIS - Government Orders (listing, 84 orders). https://www.cmchistn.com/administrators/government-orders (accessed 2026-12-17). [S28; Verified]

Planning Department, Government of Karnataka. (2025-26, data up to December 2025). Karnataka Economic Survey 2025-26 (Executive Summary). https://planning.karnataka.gov.in/uploads/media_to_upload1772862925.pdf (accessed 2026-12-04). [S29; Verified]

Department of Economics and Statistics, Government of Karnataka. (2024-25, data up to December 2024). Economic Survey of Karnataka (state finance department / DES). https://des.karnataka.gov.in/uploads/media_to_upload1756798837.pdf (accessed 2026-12-04). [S30; Verified]

Kerala State Planning Board, Government of Kerala. (2025-26, Shaili data as on 12-10-2025). Economic Review 2025 - Health chapter. https://spb.kerala.gov.in/economic-review/ER2025/62.php?pid=62 (accessed 2026-12-04). [S31; Verified]

Kerala Health Portal, Government of Kerala. (Population based survey 2024-2025;...). Non Communicable Disease - public data dashboard. https://health.kerala.gov.in/non_communicable_disease (accessed 2026-12-04). [S32; Needs confirmation]

Tamil Nadu Health Systems Project (TNHSP), Government of Tamil Nadu. (Launched 30-12-2013; page undated). 104 Health Helpline. https://tnhsp.org/pages/view/Helpline_HealthHelpline (accessed 2026-12-04). [S33; Verified]

National Health Mission, Tamil Nadu. (2026 upload; guideline document undated). Guidelines for Establishing Grievance Redressal and Health Help Line. https://nhm.tn.gov.in/wp-content/uploads/2026/Guidelines/Grievance%20Redressal/Grievance%20Redressal.pdf (accessed 2026-12-04). [S34; Verified]

Praja Seve Department, Government of Karnataka. (Live counters on 03-12-2026). Praja Seve - Integrated Public Grievance Redressal System (iPGRS). https://ipgrs.karnataka.gov.in/ (accessed 2026-12-04). [S35; Verified]

Arogyakeralam (National Health Mission Kerala). (n.d.). Grievances. https://arogyakeralam.gov.in/grievances/ (accessed 2026-12-04). [S36; Verified]

State Health Agency, Government of Kerala. (n.d.). Karunya Arogya Suraksha Padhathi (KASP) - scheme page. https://sha.kerala.gov.in/?page_id=110 (accessed 2026-12-04). [S37; Verified]

State Health Agency, Government of Kerala. (n.d.). State Health Agency Kerala - FAQ. https://sha.kerala.gov.in/?page_id=742 (accessed 2026-12-04). [S38; Verified]

State Health Agency, Government of Kerala. (Listing includes orders to 2023). State Health Agency Kerala - Government Orders (listing). https://sha.kerala.gov.in/?page_id=161&lang=en (accessed 2026-12-04). [S39; Verified]

Chief Minister's Comprehensive Health Insurance Scheme, Government of Tamil Nadu. (n.d.). CMCHIS - Salient Features. https://www.cmchistn.com/salient-features (accessed 2026-12-17). [S40; Verified]

Chief Minister's Comprehensive Health Insurance Scheme, Government of Tamil Nadu. (n.d.). CMCHIS - Procedure List. https://www.cmchistn.com/administrators/procedure-list (accessed 2026-12-17). [S41; Verified]

State Health Agency, Government of Kerala. (n.d.). Karunya Arogya Suraksha Padhathi - scheme page in Malayalam (page 1077). https://sha.kerala.gov.in/?page_id=1077 (accessed 2026-12-17). [S42; Verified]

State Health Agency, Government of Kerala. (n.d.). State Health Agency Kerala - FAQ in Malayalam (page 1129). https://sha.kerala.gov.in/?page_id=1129 (accessed 2026-12-04). [S43; Verified]

Suvarna Arogya Suraksha Trust, Government of Karnataka. (09-09-2026). Benefit Package of Ayushman Bharat - Arogya Karnataka Scheme for Government Hospitals (as on 09-09-2026). https://sast.karnataka.gov.in/sast/files/details/AB-ArK-Benefit-Package-Government.pdf (accessed 2026-12-04). [S44; Needs confirmation]

Commissionerate of Health and Family Welfare Services, Government of Karnataka. (Listing includes orders from 2004 to...). Commissionerate of Health and Family Welfare Services - Government Orders and Circulars. https://hfwcom.karnataka.gov.in/info-4/Govt++Orders+and+Circulars/en (accessed 2026-12-04). [S45; Verified]

International Institute for Population Sciences (IIPS), MoHFW. (2025). National Family Health Survey (NFHS-6) 2023-24: India and State/UT Fact Sheets. https://www.nfhsiips.in/nfhsuser/assets/National%20Family%20Health%20Survey%20%28NFHS-6%29%202023-24%20India%20and%20State-UT%20Fact%20Sheets.pdf (accessed 2026-12-17). [S46; Verified]

Government of Karnataka. (n.d.). Health and Family Welfare Department - list of services (Yuva Kanaja portal). https://yuvakanaja.karnataka.gov.in/54/health-and-family-welfare-department/en (accessed 2026-12-17). [S47; Verified]

Department of Health and Family Welfare, Government of Kerala. (2025). KANIV 108 Ambulance Project brochure. https://health.kerala.gov.in/assets/backend/uploads/Galleryitem/17603606881645280560.pdf (accessed 2026-12-17). [S48; Verified]

National Health Mission, Tamil Nadu. (n.d.). Maternal Health - National Health Mission Tamil Nadu. https://nhm.tn.gov.in/maternal-health/ (accessed 2026-12-17). [S49; Verified]

World Health Organization (IRIS). (n.d.). The Online Referral System in the state health insurance scheme of Karnataka (WHO IRIS record). https://iris.who.int/items/8d9804dc-a1b4-4fae-a87e-ef005a836823 (accessed 2026-12-17). [S50; Needs confirmation]

National Health Mission Karnataka. (n.d.). Arogya Sahayavani (104) page. https://nhm.karnataka.gov.in/45/arogya-sahayavani-%28104%29/en (accessed 2026-12-17). [S51; Not located]

\pagebreak

## Annex A. Source register summary

| Part of register | Needs confirmation | Not located | Verified |
|---|---|---|---|
| Group additions (S46-S51) | 1 | 1 | 4 |
| Individual register (S01-S45) | 5 | 2 | 38 |

Total 51 sources: Verified 42, Needs confirmation 6, Not located 3. Full register with URLs, dates and notes: research/source_register.csv; full references in section 16.

## Annex B. Comparison matrix: cell status by case

| Case | Verified (official) | Verified (secondary) | Unverified | Not found | Conflict |
|---|---|---|---|---|---|
| KA-A | 14 | 0 | 1 | 0 | 0 |
| KL-A | 12 | 0 | 1 | 0 | 2 |
| TN-A | 6 | 5 | 1 | 0 | 3 |
| KA-B | 2 | 11 | 0 | 2 | 0 |
| KL-B | 13 | 0 | 1 | 1 | 0 |
| TN-B | 15 | 0 | 0 | 0 | 0 |
| All six | 62 | 16 | 4 | 3 | 5 |

## Annex C. Decision log (current decisions)

| ID | Decision | Status | Supervisor confirmation |
|---|---|---|---|
| DEC12 | Retire the maternal and newborn pathway (Raichur; JSSK and JSY) and rebuild the group package on the Karnataka diabetes follow-up pathway | Confirmed | Yes - supervisor to note at the 18 Dec review |
| DEC13 | Defined Karnataka setting: public primary care through Ayushman Arogya Mandirs with Gruha Arogya household screening, as piloted in Kolar and extended statewide | Proposed - Kevin to confirm | Yes |
| DEC14 | Two benefits = two benefit types (hospitalisation assurance; community NCD programme), one scheme per state, giving six cases | Proposed - Kevin to confirm | Yes - one-line confirmation that this reading of 'two selected health benefits' is acceptable |
| DEC15 | One merged source register: keep S01-S45 IDs from the individual register; add S46-S51 for group-only sources | Proposed - Kevin to confirm | No |
| DEC16 | Prototype records = DF-01 to DF-06 plus two pathway records (NR-07, NR-08) | Proposed - Kevin to confirm | No |
| DEC17 | Leader-row content (assessment, current and proposed maps, five improvements) prepared by Kevin Joseph as interim coordinator, inside the brief and as a standalone note | Proposed - Kevin to confirm | Yes - whether it counts towards the leader's individual output is for the supervisor |
| DEC18 | AI assistance disclosed in every output; claims audit author column left for Kevin to initial | Proposed - Kevin to confirm | No |

Decisions DEC01-DEC11 (maternal draft) are kept in research/decision_log.csv as superseded.

## Annex D. Information gaps (open)

| ID | Case / area | Gap | Status | Priority |
|---|---|---|---|---|
| G01 | KA-A C07 | Citizen self-service enrolment or status check not found in the public sources checked (portal pages and searches listed) | Open | Medium |
| G02 | KA-A C15 | Outpatient diabetes medicine cover not found in the public sources checked (S01, S02, S03, S05) | Open | Medium |
| G03 | KL-A C03 | Enrolment statistics show 43,07,073 families and 78,83,794 beneficiaries, above the 'about 64 lakh' beneficiaries stated on the English... | Open | High |
| G04 | KL-A C07 | Beneficiary portal and CGRMS functionality not observable: both are JavaScript applications that returned no content | Open | Medium |
| G05 | KL-A C07 | A citizen self-application page was not found in the public sources checked; FAQ directs registration and additions to empanelled hospitals | Open | Medium |
| G06 | KL-A C10 | Economic Review 2025 states 597 hospitals empanelled (394 private and 203 public, including 5 Government of India hospitals) against 546... | Open | Medium |
| G07 | KL-A C11 | Malayalam FAQ directs complaints about non-working hospital counters to the District Project Coordinator; escalation levels and response... | Open | High |
| G08 | TN-A C07 | Working status of the tiles (including Search Beneficiary Details and Get Your Health History) not tested | Open | Medium |
| G09 | TN-A C09 | 1,090 procedures (with 52 diagnostics and 8 follow-up treatments) on the About and Salient Features pages, over 1,900 in the FAQ, and a... | Open | High |
| G10 | TN-A C09 | 1.48 crore families on the home page (2024), about 1.40 crore on the Salient Features page and about 1.37 crore (since January 2022) on... | Open | High |
| G11 | TN-A C10 | 2,157 hospitals displayed on the empanelled hospital list on 04-12-2026, with the government and private counters at 0; the Salient... | Open (conflict shown) | Medium |
| G12 | TN-A C11 | Helplines on the grievance page and home page (Mon-Sat 10 AM to 6 PM) while the About and Salient Features pages state 24-hour support | Open | High |
| G13 | KA-B C02 | Government order or scheme guidelines not located online | Open | Medium |
| G14 | KA-B C04 | An application form or document set was not found in the public sources checked; screening is offered at the household | Open | High |
| G15 | KA-B C05 | An identity document requirement was not found in the public sources checked | Open | High |
| G16 | KA-B C07 | A citizen-facing portal, app or booking channel was not found in the public sources checked | Open | Medium |
| G17 | KA-B C11 | A Gruha Arogya-specific grievance route was not found in the public sources checked | Open | High |
| G18 | KL-B C04 | Enrolment documents were not found in the public sources checked; treatment card and patient pass book used under IHCI | Open | High |
| G19 | KL-B C05 | An identity document requirement was not found in the public sources checked | Open | High |
| G20 | KL-B C07 | A citizen-facing booking or records portal was not found in the public sources checked | Open | Medium |
| G21 | KL-B C11 | Process and response timelines not documented | Open | High |
| G22 | TN-B C07 | A citizen-facing booking or records channel was not found in the public sources checked | Open | Medium |
| G23 | TN-B C11 | An MTM-specific grievance route was not found in the public sources checked | Open | High |
| G24 | TN-A C03 | G.O.(Ms) No. 560 order text (Tamil scan) not read; income limit rests on the listing title and S15 | Needs confirmation | Medium |
| G25 | Pathway P4 | Gruha Arogya follow-up interval, refill rule and referral criteria not published | Not found | High |
| G26 | Prototype | No testing with real users | Open | Medium |
| G27 | Cover pages | Internship period and supervisor name not stated in any file received | Open | High |

## Annex E. Files in this package

| Item | File |
|---|---|
| Group brief | report/Group_A_Final_Report.docx / .pdf |
| Pathway assessment (leader row) | report/Pathway_Assessment_Diabetes_Follow-up.docx / .pdf |
| Six-slide presentation | Group_A_Presentation.pptx / .pdf |
| Prototype | app.py, modules/, data/ (repository) |
| Data template | data/data_template.csv, docs/data_template.md |
| Test log | research/testing_log.md |
| Technical handover | docs/technical_handover.md |
| Source register (merged) | research/source_register.csv |
| Journey maps | docs/maps/*.mmd and .png |
| Contribution record | research/contribution_record.csv |
| Individual outputs (Kevin Joseph) | Individual/ folder: matrix, report, maps, source register, claims audit, corrections tracker |
