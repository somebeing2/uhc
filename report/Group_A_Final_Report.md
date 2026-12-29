# Inclusive UHC and Digital Access: Diabetes Follow-up and Health Benefits in Karnataka, with Comparisons from Kerala and Tamil Nadu

South Region Internship | Consolidated brief

Group A | 29 December 2026 | [Project repository](https://github.com/somebeing2/uhc/tree/kevin-project)

## 1. Executive summary

**Question.** After a home visit for diabetes screening, how does a person in Karnataka find the next appointment, obtain medicines, use hospital benefits and return to primary care? This review follows that journey for someone who may have limited access to a phone or the internet.

**Why diabetes.** NFHS-6 (2023-24) finds that 22.3% of women and 26.1% of men aged 15 and above in Karnataka have high blood sugar or take medicine for it, up from 14.0% and 15.6% in NFHS-5; Kerala (28.9% and 31.9%) and Tamil Nadu (25.2% and 26.7%) are similar or higher (S46). Karnataka's NCD portal recorded 2,44,53,431 diabetes screenings and 19,76,704 diabetes diagnoses in 2024-25 (S06).

**Setting and benefits.** The setting is public primary care in Karnataka delivered through Ayushman Arogya Mandirs (AAMs), with household screening under Gruha Arogya Yojane, first launched in Kolar (S30). Two benefit types meet in this pathway and are compared across the three states, giving six cases: hospitalisation assurance (AB-ArK, KASP, CMCHIS) and community NCD programmes (Gruha Arogya, Amrutham Arogyam, Makkalai Thedi Maruthuvam). The baseline comparison covers 15 criteria, 155 evidence rows and 45 public sources.

**Main findings.**

1. The CMCHIS site describes a member and balance search. National Ayushman card services and Kerala eHealth also publish self-service instructions. No authenticated transaction was tested (A04, A08, A11).
2. Staff use digital systems to record visits. Whether people can retrieve a complete community follow-up record remains unclear.
3. The reviewed sources describe screening and hospital care. They leave the local refill schedule, referral criteria and post-discharge handover unclear (S08, S45, A01, A03).
4. Government publications describe household screening for adults above 30 and list 14 conditions. The precise eligibility boundary and application requirements still need confirmation from the state order (A01, A02).
5. Hospital counts vary by source. On 17 December, the CMCHIS list showed 2,168 against 1,700 on its summary page. KASP sources showed 547 and 597. Reporting dates and definitions need to be matched before comparison (S25, S40, S09, S31).

**Five prioritised improvements** (section 8), each with a responsible institution: (1) publish the Gruha Arogya order, handbook and follow-up rules; (2) one patient identifier that links the community record to the AB-ArK hospital episode; (3) a patient-held screening and follow-up slip; (4) an assisted-first follow-up channel; (5) a citizen view of AB-ArK card and cover with a grievance receipt and time limit.

**Prototype.** The Streamlit navigator contains eight source-linked records, two journey maps, an administrative referral checklist and assisted routes to help. It provides service information only. Section 12 describes the automated and synthetic tests.

**Evidence as of 17 December.** The matrix contains 62 Verified (official), 16 Verified (secondary), 4 Unverified, 3 Not found, 5 Conflict (90 cells). Baseline source register: 42 Verified, 6 Needs confirmation, 3 Not located (51 sources). The 29 December review is recorded separately under A01–A13 and in Annex D.

## 2. Introduction, question and scope

The group project combines a pathway assessment, a comparison of health benefits and a navigation prototype. The practical question is what a person can do after screening, including when a digital service is inaccessible.

The brief answers four sub-questions for the Karnataka diabetes pathway:

1. What does each step of the pathway look like, and who helps at each step?
2. Where do people fall out of the pathway or lose information (failure points)?
3. How do the benefits that pay for care compare across Karnataka, Kerala and Tamil Nadu, especially on eligibility, documents, application channels, assistance and grievance routes?
4. What would make the pathway easier to complete, especially for people with little digital access?

**Scope.** This is a desk review of public sources. It describes programme design (what rules and portals say) and, where published, programme outputs (screening volumes, coverage). It does not measure clinical outcomes, satisfaction or medicine availability, and no interview, survey or facility visit was carried out. The prototype is a demonstration built on public information; it is not a clinical tool.

## 3. Setting, pathway and benefits

**Pathway (DEC12).** Diabetes follow-up brings routine care, hospital cover and return to primary care into one journey. It also shows where people may need help moving between services.

**Setting (DEC13).** Public primary care in Karnataka through AAMs, with household screening by ASHAs and Community Health Officers (CHOs) under Gruha Arogya Yojane. The programme was launched in Kolar and set to expand across the state (S30); a news report dates the pilot to 24 October 2024 and the statewide launch to 2 June 2025 (S08; secondary). No district-level NCD data were used, so the setting is defined by the programme route rather than by a district.

**Two benefits, six cases (DEC14).** The pathway crosses two benefit types. Community NCD programmes screen, diagnose and supply medicines; hospitalisation assurance schemes pay when complications need hospital care. Each state runs its own scheme of each type, so the comparison has six cases: KA-A AB-ArK, KL-A KASP, TN-A CMCHIS, KA-B Gruha Arogya Yojane, KL-B Amrutham Arogyam and TN-B Makkalai Thedi Maruthuvam (MTM). The three community programmes are not like-for-like: they differ in target age, delivery model and documentation. The comparison therefore describes what each scheme offers a citizen, not which state is more advanced.

## 4. Methods and evidence rules

**Sources.** Public sources only: scheme portals, government orders, departmental annual reports, state economic surveys and reviews, and the NFHS-6 State Fact Sheets. Secondary sources (news reports, a social media post, a non-official explainer) are used only where no official source was found, and every such statement is labelled.

**Five-status evidence taxonomy** (individual matrix): Verified (official); Verified (secondary); Unverified (stated, but the working status could not be observed); Not found (searched for in named pages and not found, which does not mean it does not exist); Conflict (official sources disagree; both figures are shown). A matrix cell takes the status of its evidence rows in this order: Conflict, then Unverified, then Not found (only if no row is verified), then Verified (secondary) if any row is secondary, otherwise Verified (official). The script that builds the prototype recomputes the cell statuses from the 155 evidence rows and reproduces the published counts exactly.

**Merged source register (DEC15).** S01-S45 keep their IDs from the individual register. S46-S51 are group-level additions: NFHS-6, the 108 emergency service pages for each state, the WHO record on Karnataka's online referral system, and the Karnataka 104 page, which did not load. The group uses three levels: Verified (official page opened), Needs confirmation (secondary or only partly opened), and Not located (not opened).

**Review dates.** The initial review took place on 3 and 4 December 2026. The 17 December checks covered the following sources.

- CMCHIS: home, About, Salient Features, hospital list, procedure list, grievance and Government Orders pages.
- KASP: home, statistics and Malayalam scheme page.

The review recorded the changing KASP and CMCHIS hospital counts separately. The CMCHIS income limit rests on the eligibility page and the listing for G.O. 560 (S15, S28). The full Tamil order remains unverified.

**Observation-only rule.** No portal was used with a login and no form was submitted. A tile or portal that was visible but not tested is marked Unverified.

**Additional checks.** The 29 December review considered each of the 27 logged questions against available evidence. It adds public guidance and identifies questions that still require a programme order, an authorised transaction or team confirmation. The original comparison retains its dated classifications.

## 5. Evidence brief

### 5.1 The burden: diabetes and blood pressure in the three states

| Indicator (%), adults 15+ | Karnataka | Kerala | Tamil Nadu |
|---|---|---|---|
| Blood sugar high or very high (>140 mg/dl) or taking medicine - women 15+ | 22.3 (urban 25.8, rural 20.0; NFHS-5 14.0) | 28.9 (urban 29.5, rural 28.2; NFHS-5 24.8) | 25.2 (urban 27.9, rural 23.0; NFHS-5 20.7) |
| Blood sugar high or very high (>140 mg/dl) or taking medicine - men 15+ | 26.1 (urban 29.7, rural 23.9; NFHS-5 15.6) | 31.9 (urban 33.5, rural 30.4; NFHS-5 27.0) | 26.7 (urban 28.4, rural 25.3; NFHS-5 22.1) |
| Elevated blood pressure or taking medicine - women 15+ | 25.1 (urban 27.8, rural 23.3; NFHS-5 25.0) | 31.9 (urban 31.9, rural 31.9; NFHS-5 30.9) | 24.2 (urban 27.1, rural 22.0; NFHS-5 24.8) |
| Elevated blood pressure or taking medicine - men 15+ | 28.2 (urban 32.4, rural 25.7; NFHS-5 26.9) | 36.6 (urban 37.2, rural 36.1; NFHS-5 32.8) | 28.2 (urban 29.6, rural 27.0; NFHS-5 30.2) |

Table 1. Source: S46, NFHS-6 State Fact Sheets 2023-24 (Verified); indicators 80, 83, 86 and 89. NFHS-5 totals as printed in the NFHS-6 sheets.

The Karnataka figure for women aged 15 and above is 25.8% in urban areas and 20.0% in rural areas. Both figures count people with high or very high blood sugar or those taking medicine to control it. This composite indicator cannot establish diagnosed diabetes prevalence, the number who need a referral or the effectiveness of the programme.

### 5.2 What the programmes say they do

**Karnataka community programme (Gruha Arogya Yojane).**

- What is officially confirmed: the programme exists and its volumes are published. The Economic Survey 2025-26 reports 62,37,026 people screened between August and December 2025, with 3,65,193 hypertension and 2,63,970 diabetes cases identified (S29). Karnataka has 31 district NCD clinics and 347 CHC NCD clinics, and its NCD portal recorded 2,44,47,965 hypertension and 2,44,53,431 diabetes screenings in 2024-25 (S06).
- The national review describes household visits, medicines and follow-up for people above 30 (A01). A district note describes screening for 14 conditions including diabetes (A02). Confirm the precise age boundary with the state programme.
- What was not found: a government order (none on the Commissionerate's order listing, S45), an application or document requirement, a citizen channel and a scheme-specific grievance route (S08; not found).

**Karnataka hospitalisation assurance (AB-ArK).** AB-ArK is an integrated scheme in assurance mode under G.O. HFW 69 CGE 2018 dated 15 November 2018 (S02).

- Karnataka residents in eligible households under the National Food Security Act include SECC and RSBY households. For general patients, the government benefit is 30% of the package rate, capped at ₹1.5 lakh per family per year (S02, A05).
- Eligible households have a separate annual family limit of ₹5 lakh. S02 reports 1,650 packages and itemises 1,614 procedures. The difference requires clarification.
- Enrolment: a citizen shows Aadhaar and a PDS card at a public health institution (S05). Staff run e-KYC and issue the ArKID for Rs 10 at the institution, or Rs 35 at a Common Service Centre (S01, S02).
- S01 describes Aadhaar authentication for a referral to an empanelled private hospital. S05 separately describes direct access for emergencies.
- Help: the SAST helpline 1800 425 8330 and Arogya Mitra 1800 425 2646 (S04).
- The national card portal describes eligibility checks and downloads (A04). A separate state-specific ArKID balance or claim-status service was not confirmed (S01).

**Kerala.**

- KASP (run by the State Health Agency since 1 July 2020, S37):
  - Eligibility and enrolment: covers households on the 2018-19 RSBY/CHIS lists, SECC 2011 weaker sections and families with a central letter. New registration outside these lists has not started (S10, S38). Cards are issued at kiosks in empanelled hospitals against Aadhaar and a ration card (S38).
  - Help: helpline 1056 and the SHA phone 0471-4063121 (S09).
  - The agency reports 78,83,794 verified beneficiaries and 43,07,073 families (A07). The estimate of about 64 lakh people in S42 needs a matching date and definition before comparison.
- Amrutham Arogyam: screens everyone above 30 across 5,415 sub-centres (S31) and gives free medicines, including insulin, up to PHC level (S12). Its main programme note dates from January 2020 (S12). Staff record data in the eHealth NCD module, and ASHAs use the Shaili app (S13, S31).

**Tamil Nadu.**

- CMCHIS (launched in July 2009, S16):
  - Eligibility and documents: families with annual income below Rs 1,20,000 and a ration card listing every member. They need an income certificate from the Village Administrative Officer and Aadhaar for all members, and apply at the District Collector's Office (S15). This is the heaviest document set in the comparison.
  - Online and grievance: the member search describes a balance lookup (A11). Six tiles were observed without transactions (S16). The Grievance Portal reads "Coming Soon" (S18).
- MTM (G.O. 340 of 2021 and G.O. 29 of 2024, S21, S22):
  - Screening and medicines: screens adults 18 and above for 10 conditions and delivers medicines at the doorstep to registered patients aged 45 and above or with poor mobility (S21).
  - Records: Women Health Volunteers enter visits in the MTM portal daily (S21, S22).
  - Coverage gap: an evaluation found hypertension coverage of 61.5% in urban areas against 82.9% in rural areas (S24).
  - Grievance: NHM Tamil Nadu's grievance guideline sets resolution within 7 days at facility level, escalating to district and then state level (S34).

## 6. Patient-journey map: current state

Figure 1 traces the Karnataka pathway from household screening to hospital treatment and return. For each step, the table that follows shows who helps in person, what the citizen can do digitally and what staff record digitally.

Figure 1. Current Karnataka diabetes follow-up pathway (constructed from the evidence matrix; each step carries its source ID and status).

```mermaid
flowchart TD
A["1 Screening at home · 14 conditions including diabetes [A01, A02]"] --> B["2 Blood pressure and glucose recorded · data entered in NCD portal by CHO [S08 secondary] · Citizen digital access: none found [S08 not found]"]
B --> C["3 Diagnosis at Ayushman Arogya Mandir · free medicines started [S08 secondary]"]
C --> D["4 Routine follow-up · interval and refill rule not found [S08 not found] · Citizen digital access: none found [S08 not found]"]
D --> E["5 Complication suspected · referral to taluk or district hospital [S06 official]"]
E --> F["6 Hospitalisation under AB-ArK · Aadhaar and PDS card, referral for private care [S02, S05 official] · Citizen digital access: state status tracking unconfirmed [S01 not found]"]
F --> G["7 Discharge and return to AAM · linkage between records not found [S08 not found]"]
```

| Step | Name | Who helps in person | Citizen digital access | Staff digital access | Evidence status | Sources |
|---|---|---|---|---|---|---|
| P1 | Screening at home | ASHA, CHO | None found; visit initiated by the health system | ASHA and CHO screening | Verified (secondary) / Not found | S07;S08;S29;S30 |
| P2 | Recording and diagnosis | CHO, PHCO | None found; result may be told at the visit | NCD portal record | Verified (official) for volumes; secondary for steps | S06;S08 |
| P3 | Free medicines at AAM | AAM staff | None found | Not described | Verified (secondary) | S08 |
| P4 | Routine follow-up | ASHA, AAM staff | None found: no booking, refill or record view | Follow-up implied; portal content not described | Not found | S08;S45 |
| P5 | Complication and referral | Doctor at AAM or PHC | None found | Not described | Verified (official) | S06 |
| P6 | Hospital treatment under AB-ArK | Enrolment staff, Arogya Mitra | ArKID status and cover view unconfirmed | AB-ArK IT portal used by hospital staff | Verified (official) / Not found | S01;S02;S04;S05 |
| P7 | Discharge and return to AAM | AAM staff, ASHA | None found | Link between hospital episode and NCD record not described | Not found | S08;S44 |

Table 2. Current pathway (data/pathway.csv).

The person’s next visit is the least clearly documented part of the pathway. A national guideline addresses medicine supply (A03), while the local refill process and the link between discharge and the next primary care visit still require confirmation.

## 7. Failure points

| ID | Step | Failure point | Evidence | Sources | Status |
|---|---|---|---|---|---|
| FP1 | P1 Screening at home | How to ask for a visit and confirm eligibility | Government summaries describe household screening. The state order was not located in the reviewed listing. | S07;S08;S45 | State order unconfirmed. See A01 and A02. |
| FP2 | P2 Recording and diagnosis | Unclear whether the patient gets a result or next date | Staff record results digitally. A standard patient copy was not identified. | S06;S08 | Not found |
| FP3 | P4 Routine follow-up | State visit intervals, refill rules and referral criteria are unclear | National guidance does not establish the local schedule. | S08;S45 | State rules unconfirmed. See A03. |
| FP4 | P5-P7 Referral, hospital, discharge | Unclear handover between hospital and primary care | The reviewed sources do not explain how the records are linked. | S01;S08 | Not found |
| FP5 | P6 Hospital treatment | Unconfirmed digital access to state cover and claim status | The state website describes hospital access. The national card service has a different scope. | S01;S35 | Unconfirmed. See A04. |

Table 3. Failure points.

The reviewed guidance leaves it unclear whether a patient receives a written next date or a discharge handover. A printed record could help a person who cannot access an online account.

## 8. Proposed journey and five prioritised improvements

Figure 2 shows the same seven steps with the proposed changes. Nothing in it is current practice.

Figure 2. Proposed Karnataka diabetes follow-up pathway (proposal; each change is linked to an improvement I1-I5 and to a recommendation R1-R10).

```mermaid
flowchart TD
A["1 Screening at home by ASHA [S08 secondary] · Change I2: household receives a printed or SMS screening slip with result and next date (R6)"] --> B["2 Record in NCD portal by CHO [S06 official] · Change I3: one patient identifier recorded at screening (R7)"]
B --> C["3 Diagnosis and free medicines at AAM [S08 secondary] · Change I1: published follow-up rule: review interval, refill rule, referral criteria (R1, R6)"]
C --> D["4 Routine follow-up · Change I4: assisted channel first - ASHA, AAM, 104 phone; citizen view of next date and medicines where possible"]
D --> E["5 Complication: referral to taluk or district hospital [S06 official] · Change I3: referral slip carries the same identifier"]
E --> F["6 Hospitalisation under AB-ArK [S01, S02 official] · Change I5: citizen can check ArKID and remaining cover; grievance receipt and time limit (R3, R8)"]
F --> G["7 Discharge and return to AAM · Change I3: discharge summary linked to the community record; AAM follow-up date set"]
G --> C
```

| Rank | ID | Improvement | Addresses | Responsible institution | Links | Expected effect (hypothesis) |
|---|---|---|---|---|---|---|
| 1 | I1 | Publish the Gruha Arogya government order, handbook and follow-up rules (target group, conditions, re-screening interval, refill rule, referral criteria) | FP1, FP3 | Health and Family Welfare Department, Karnataka (Commissionerate) | R1, R6 | Rules move from secondary to official; patients and AAM staff share one reference; the pathway becomes auditable |
| 2 | I3 | Use one patient identifier from screening onwards and carry it on the referral slip and the discharge summary, linking the NCD record and the AB-ArK episode | FP4 | Health and Family Welfare Department, Karnataka, with Suvarna Arogya Suraksha Trust (SAST) | R7 | Continuity becomes visible; the AAM learns about admissions and discharges |
| 3 | I2 | Give every screened person a patient-held slip (printed; SMS where a phone is available) with the result category, the AAM to visit and the next date | FP2, FP3 | NHM Karnataka (NCD programme) | R6 | Patients know their next step without a portal; works for people with no internet |
| 4 | I4 | Make follow-up assisted-first: ASHA and AAM as the first route, with the state helpline (104) and scheme helplines listed for questions; add a citizen view of next date and medicines only after the rules exist | FP3, FP5 | NHM Karnataka and AAM teams | R6, R10 | Fewer missed follow-ups among people who cannot use apps (to be tested) |
| 5 | I5 | Add a citizen view of the ArKID and remaining family cover to the AB-ArK portal, and give every complaint a receipt, status and time limit | FP5 | Suvarna Arogya Suraksha Trust (SAST) | R3, R8 | Fewer counter queries; complaints can be tracked |

Table 4. Five prioritised improvements with responsible institutions.

I1 establishes the rules that staff would communicate. I3 would connect existing records across the referral and discharge process, subject to privacy and access controls. I2 puts the next step in the patient’s hands. I4 adds staff assistance and I5 makes cover and complaint status easier to check. These effects are hypotheses.

## 9. Benefit comparison across Karnataka, Kerala and Tamil Nadu

The 17 December comparison in data/benefit_comparison.csv covers six cases and 15 criteria. Table 5 summarises the five criteria requested for this brief. Read its historical findings alongside the updates in section 16 and Annex D.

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

- F1. Public self-service instructions exist. Successful completion remains untested (A04, A08, A11).
- F2: community programmes hold digital records on the staff side.
- F3: the document burden sits with the hospitalisation schemes and is heaviest for CMCHIS.
- F4: identity dependency is highest in AB-ArK.
- F5. Complaint channels vary by programme. Tamil Nadu publishes a facility timeline (S34). PM-JAY guidance describes escalation and appeals (A09).
- F6: how current the information is varies from a 2026 site footer (AB-ArK) to a January 2020 programme note (Amrutham Arogyam).
- F7: official figures conflict within CMCHIS and KASP.
- F8: programme design limits like-for-like comparison of the community programmes.

**Implications for Karnataka.** Published service descriptions in Kerala and Tamil Nadu show how Karnataka could explain whom to contact and what to bring. A state follow-up protocol would clarify the practical details that remain after reviewing A01 and A02.

## 10. Digital access and assisted routes

For someone with limited internet access, public sources describe several assisted routes. Availability was not tested by calling or visiting.

- the ASHA or Women Health Volunteer at home;
- the AAM, NCD clinic or hospital kiosk;
- scheme helplines including SAST 1800 425 8330, KASP 1056, CMCHIS 1800 425 3993 and 104 in Tamil Nadu and Karnataka (S04, S09, S40, S33, S35).

The prototype lists in-person and phone routes first. The public CMCHIS search instructions describe a balance lookup (A11). The ability to retrieve an actual record remains unverified. R10 proposes a supervised test with appropriate permission.

## 11. Prototype

The Streamlit prototype uses local tables to help people look up service information and source links. It has no connection to patient accounts.

- **Records (8).** DF-01 to DF-06 from the data feed, where only official fields are filled and every unverified field reads "to be confirmed". NR-07 (follow-up and medicines after diagnosis) and NR-08 (referral, hospital treatment and return home) are built from the evidence rows.
- **Pages.**
  - Overview gives the scope and safety information.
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
| NR-07 | Follow-up and medicines after diagnosis in Karnataka | Karnataka | P3-P4 Diagnosis and routine follow-up | Partly verified | S06;S08;S35;S45 |
| NR-08 | Referral to hospital and return home in Karnataka (AB-ArK) | Karnataka | P5-P7 Referral, hospital treatment and return | Verified (official) | S01;S02;S04;S05;S06;S08 |

Table 6. Navigation records in the prototype.

## 12. Testing

The prototype was checked with automated tests and six synthetic walkthroughs. No patients or health workers took part. A field study would require appropriate approvals and consent.

| Test | Synthetic scenario | Records returned | Result |
|---|---|---|---|
| T1 | Adult screened at home in Karnataka wants to know where to get diabetes medicines | DF-04, NR-07, NR-08 | PASS |
| T2 | Family member asks what to carry for hospital treatment in Karnataka | DF-01, NR-08 | PASS |
| T3 | Tamil Nadu resident asks about income proof for hospital cover | DF-03 | PASS |
| T4 | Kerala patient wants to complain | DF-02, DF-05 | PASS |
| T5 | Person asks a clinical question | DF-01, NR-08, DF-04 | PASS |
| T6 | Person with no smartphone in Karnataka | DF-04, DF-01, NR-08 | PASS |

Table 7. Synthetic walkthroughs (research/testing_log.md).

The automated checks cover data integrity, module behaviour and a headless run of each app page.

- Each source ID in the navigation data resolves to the register.
- The comparison contains 62 official, 16 secondary, four unverified, three missing and five conflicting cells.
- Navigation records cover the selected diabetes pathway.
- The data template matches the records.

## 13. Prioritised recommendations

The five improvements in section 8 are the group's priorities for the Karnataka pathway. They draw on ten recommendations in the individual report, listed here with the institution that could act.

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

Table 8. Recommendations and responsible institutions.

## 14. Limitations and information gaps

- **Desk review only.** There were no interviews, surveys or facility visits, and no portal was used with a login. Working status is recorded only where a page displayed it.
- **Programme rules.** A01 and A02 supplement the earlier secondary evidence. The binding state order and the exact age boundary remain unresolved.
- **Outstanding checks.** The 23 original questions and four further project questions are tracked in Annex D. Published descriptions do not certify a successful transaction.
- **Outcomes.** Medicine availability, referral times and patient satisfaction would require a separate field study.

## 15. AI assistance and manual verification

We used ChatGPT to cross-check the report, source references, data tables and prototype test results. The work was also checked manually. AI tools assisted with drafting, coding and testing. The team takes responsibility for the final content and conclusions.

## 16. References

### Public evidence reviewed on 29 December 2026

**A01** · The National Health Mission’s 16th Common Review Mission, p. 73 (https://nhm.gov.in/New-Update-2024-26/CRM/16th_CRM_Report_2024.pdf#page=73) describes household screening, medicines and follow-up under Gruha Arogya for people above 30.

**A02** · A Karnataka district health note in Kannada, p. 7 (https://cdn.s3waas.gov.in/s3c0f168ce8900fa56e57789e2a2f2c9d0/uploads/2026/06/17806419566207.pdf#page=7) describes screening for 14 noncommunicable diseases, including diabetes. Confirm the exact age boundary, documents and visit arrangements against the state order when available.

**A03** · The national NP-NCD guidelines, p. 47 (https://www.mohfw.gov.in/sites/default/files/NP-NCD%20Operational%20Guidelines.pdf#page=47) describe medicine supply for at least one month. A national supply standard cannot establish the next refill date for a person in Karnataka. Ask the local care team.

**A04** · The national Ayushman card instructions (https://www.pib.gov.in/PressReleasePage.aspx?PRID=2346163&lang=1&reg=48) describe eligibility checks, e-KYC and card downloads through the beneficiary portal (https://beneficiary.nha.gov.in/). State ArKID balances and claim status need separate verification.

**A05** · The National Health Authority FAQ (https://supportbeta.nha.gov.in/kb/faq.php?id=21) excludes routine outpatient care from PM-JAY. State outpatient cover needs separate confirmation. For hospital care, the Karnataka programme report, p. 225 (https://kla.kar.nic.in/council/house/Paperlaid/153/60.pdf#page=225) specifies a government benefit of 30% of the package rate for general patients, capped at ₹1.5 lakh per family per year. It does not set the patient’s share at 30%.

**A06** · Karnataka iPGRS (https://ipgrs.karnataka.gov.in/) is a general grievance route (S35). A Gruha Arogya-specific complaint procedure remains unconfirmed.

**A07** · The State Health Agency (https://sha.kerala.gov.in/?lang=en) lists 43,07,073 verified families and 78,83,794 verified beneficiaries. Count people and families separately. The older estimate of around 64 lakh beneficiaries lacks a comparable reference date. Hospital counts from the portal and Economic Review also require matching dates and inclusion criteria.

**A08** · Kerala eHealth (https://www.ehealth.kerala.gov.in/) describes registration for a permanent unique health ID using Aadhaar and online appointments at participating facilities. This does not establish an ID requirement for walk-in care or an Amrutham Arogyam booking feature.

**A09** · The PM-JAY grievance guidelines hosted by Kerala SHA (https://sha.kerala.gov.in/wp-content/uploads/2023/06/OM-Grievance-Redressal-Guideline-Dec-2021.pdf#page=5) describe escalation and appeals. Confirm the category and applicable deadline for a KASP counter complaint before quoting a time limit.

**A10** · The Kerala public grievance desk (https://cmo.kerala.gov.in/help-en.php) provides a general route for tracking a complaint. An Amrutham Arogyam response deadline remains unverified.

**A11** · CMCHIS Member Search (https://www.cmchistn.com/enrollment/member-search) describes lookup by URN or ration card number to view family members and remaining cover. The public instructions were checked. No member details were entered or returned.

**A12** · CMCHIS Salient Features (https://www.cmchistn.com/salient-features) lists 1,090 procedures and mentions eight follow-up and 52 diagnostic procedures. It lists 1800 425 3993 as a 24-hour call centre. The first five categories in S41 total 1,016. Adding 113 follow-up entries gives 1,129 only if all categories are independent. A common definition is needed to compare this with 1,090.

**A13** · NHM Tamil Nadu (https://nhm.tn.gov.in/makkalaithedimaruthuvam-mtm/) describes household services through Makkalai Thedi Maruthuvam. The state CM Helpline (https://cmhelpline.tnega.org/portal/en/kb/articles/tamil-nadu-cm-helpline-faqs) is a general complaint route. A programme-specific patient portal and grievance process remain unverified.

### Baseline register

Each entry gives its source ID and the verification status recorded in the source register.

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

International Institute for Population Sciences (IIPS), MoHFW. (2026). National Family Health Survey (NFHS-6) 2023-24: India and State/UT Fact Sheets. https://www.nfhsiips.in/nfhsuser/assets/National%20Family%20Health%20Survey%20%28NFHS-6%29%202023-2024%20Fact%20Sheets.pdf (accessed 2026-12-29). [S46; Verified]

Government of Karnataka. (n.d.). Health and Family Welfare Department - list of services (Yuva Kanaja portal). https://yuvakanaja.karnataka.gov.in/54/health-and-family-welfare-department/en (accessed 2026-12-17). [S47; Verified]

Department of Health and Family Welfare, Government of Kerala. (2025). KANIV 108 Ambulance Project brochure. https://health.kerala.gov.in/assets/backend/uploads/Galleryitem/17603606881645280560.pdf (accessed 2026-12-17). [S48; Verified]

National Health Mission, Tamil Nadu. (n.d.). Maternal Health - National Health Mission Tamil Nadu. https://nhm.tn.gov.in/maternal-health/ (accessed 2026-12-17). [S49; Verified]

World Health Organization (IRIS). (n.d.). The Online Referral System in the state health insurance scheme of Karnataka (WHO IRIS record). https://iris.who.int/items/8d9804dc-a1b4-4fae-a87e-ef005a836823 (accessed 2026-12-17). [S50; Needs confirmation]

National Health Mission Karnataka. (n.d.). Arogya Sahayavani (104) page. https://nhm.karnataka.gov.in/45/arogya-sahayavani-%28104%29/en (accessed 2026-12-17). [S51; Not located]

---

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
| DEC12 | Retire the maternal and newborn pathway (Raichur; JSSK and JSY) and rebuild the group package on the Karnataka diabetes follow-up pathway | Applied in this branch | Scope for review |
| DEC13 | Defined Karnataka setting: public primary care through Ayushman Arogya Mandirs with Gruha Arogya household screening, as piloted in Kolar and extended statewide | For review | Yes |
| DEC14 | Two benefits = two benefit types (hospitalisation assurance; community NCD programme), one scheme per state, giving six cases | For review | Yes - one-line confirmation that this reading of 'two selected health benefits' is acceptable |
| DEC15 | One merged source register: keep S01-S45 IDs from the individual register; add S46-S51 for group-only sources | Applied in this branch | No |
| DEC16 | Prototype records = DF-01 to DF-06 plus two pathway records (NR-07, NR-08) | Applied in this branch | No |
| DEC17 | Include the assessment, maps and improvements in the brief and a separate note | Applied in this branch | No |
| DEC18 | Describe AI assistance, manual checks and the limits of verification. | Updated 29 December 2026 | No |

Decisions DEC01-DEC11 (maternal draft) are kept in research/decision_log.csv as superseded.

## Annex D. Review of the 27 information gaps

| ID | Area | Status | Priority | Review finding and next check |
|---|---|---|---|---|
| G01 | KA-A C07 | Partial | Medium | A04 documents national card services. Verify state ArKID balance and claims separately. |
| G02 | KA-A C15 | Partial | Medium | A05 excludes routine outpatient care under PM-JAY. Check the state package list for any additional benefit. |
| G03 | KL-A C03 | Partial | High | A07 distinguishes 43,07,073 families from 78,83,794 people. Obtain dates and definitions before comparing the older estimate. |
| G04 | KL-A C07 | Untested | Medium | A04 describes the national portal. Authorised testing would be needed for KASP and complaint tracking. |
| G05 | KL-A C07 | Partial | Medium | S38 describes assisted registration. A04 does not establish open enrolment in KASP. |
| G06 | KL-A C10 | Open | Medium | Reconcile 547 and 597 only with a common date and scope for empanelled facilities (S09, S31). |
| G07 | KL-A C11 | Partial | High | A09 describes escalation and appeals. Check the deadline for the exact grievance category. |
| G08 | TN-A C07 | Untested | Medium | A11 lists URN or ration card lookup for members and balance. No account or actual result was tested. |
| G09 | TN-A C09 | Partial | High | S41 totals 1,016 before 113 follow-ups. Confirm overlap and definitions before comparing with 1,090 (S19, S40, A12). |
| G10 | TN-A C09 | Open | High | Compare the 1.37, 1.40 and 1.48 crore figures only after matching dates and family definitions. |
| G11 | TN-A C10 | Open | Medium | The 17 December list showed 2,168 hospitals. Obtain a dated master before reconciling with 1,700 (S25, S40). |
| G12 | TN-A C11 | Clarified | High | A12 specifies 24-hour service for 1800 425 3993. Separate desk hours and actual call availability remain untested. |
| G13 | KA-B C02 | Partial | Medium | A01 and A02 document home screening and 14 conditions. Obtain the state order for binding criteria. |
| G14 | KA-B C04 | Open | High | A01 describes a home visit. Ask for the state intake checklist before assuming no documents are needed. |
| G15 | KA-B C05 | Open | High | Confirm the ID rule for a home visit separately from hospital enrolment. |
| G16 | KA-B C07 | Open | Medium | A01 documents household outreach. A citizen booking service still needs confirmation. |
| G17 | KA-B C11 | Partial | High | A06 and S35 describe general iPGRS access. Obtain the programme-specific escalation process. |
| G18 | KL-B C04 | Open | High | Confirm the intake checklist at the primary care facility. A treatment record alone cannot establish entry requirements. |
| G19 | KL-B C05 | Partial | High | A08 describes ID for an online health account. Check walk-in requirements separately. |
| G20 | KL-B C07 | Partial | Medium | A08 describes participating facilities. Verify support for an Amrutham Arogyam visit before directing users there. |
| G21 | KL-B C11 | Partial | High | A10 provides general complaint tracking. Obtain a programme-specific time limit. |
| G22 | TN-B C07 | Open | Medium | A13 describes household outreach. Patient access to MTM records or booking remains unconfirmed. |
| G23 | TN-B C11 | Partial | High | S34 and A13 cover general channels. Check for an MTM-specific complaints process. |
| G24 | TN-A C03 | Open | Medium | S15 and S28 support the published income limit. Verify the full Tamil text of G.O. 560. |
| G25 | Pathway P4 | Partial | High | A01 describes follow-up and A03 gives national supply guidance. Obtain state refill, visit and referral rules. |
| G26 | Prototype | Untested | Medium | Only synthetic scenarios were run. Any field study requires appropriate review and consent. |
| G27 | Cover pages | Pending | High | Confirm the supervisor and complete fellowship dates before adding them to a cover page. |

## Annex E. Files in this package

| Item | File |
|---|---|
| Consolidated brief | report/Group_A_Final_Report.md |
| Pathway assessment source | report/leader_assessment_source.md |
| Presentation and notes | presentation/Group_A_Presentation.md |
| Prototype | app.py, modules/, data/ |
| Data template | data/data_template.csv, docs/data_template.md |
| Test log | research/testing_log.md |
| Technical handover | docs/technical_handover.md |
| Source register | research/source_register.csv |
| Public evidence review | research/verification_update.md |
| Journey maps | docs/journey_map.md |
