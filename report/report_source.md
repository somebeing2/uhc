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

{{TABLE:indicators}}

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

![Figure 1. Current Karnataka diabetes follow-up pathway (constructed from the evidence matrix; each step carries its source ID and status).](docs/maps/fig8_KA_diabetes_pathway_current.png)

{{TABLE:pathway_current}}

The person’s next visit is the least clearly documented part of the pathway. A national guideline addresses medicine supply (A03), while the local refill process and the link between discharge and the next primary care visit still require confirmation.

## 7. Failure points

{{TABLE:failures}}

The reviewed guidance leaves it unclear whether a patient receives a written next date or a discharge handover. A printed record could help a person who cannot access an online account.

## 8. Proposed journey and five prioritised improvements

Figure 2 shows the same seven steps with the proposed changes. Nothing in it is current practice.

![Figure 2. Proposed Karnataka diabetes follow-up pathway (proposal; each change is linked to an improvement I1-I5 and to a recommendation R1-R10).](docs/maps/fig9_KA_diabetes_pathway_proposed.png)

{{TABLE:improvements}}

I1 establishes the rules that staff would communicate. I3 would connect existing records across the referral and discharge process, subject to privacy and access controls. I2 puts the next step in the patient’s hands. I4 adds staff assistance and I5 makes cover and complaint status easier to check. These effects are hypotheses.

## 9. Benefit comparison across Karnataka, Kerala and Tamil Nadu

The 17 December comparison in data/benefit_comparison.csv covers six cases and 15 criteria. Table 5 summarises the five criteria requested for this brief. Read its historical findings alongside the updates in section 16 and Annex D.

{{TABLE:comparison_summary}}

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

{{TABLE:records}}

## 12. Testing

The prototype was checked with automated tests and six synthetic walkthroughs. No patients or health workers took part. A field study would require appropriate approvals and consent.

{{TABLE:tests}}

The automated checks cover data integrity, module behaviour and a headless run of each app page.

- Each source ID in the navigation data resolves to the register.
- The comparison contains 62 official, 16 secondary, four unverified, three missing and five conflicting cells.
- Navigation records cover the selected diabetes pathway.
- The data template matches the records.

## 13. Prioritised recommendations

The five improvements in section 8 are the group's priorities for the Karnataka pathway. They draw on ten recommendations in the individual report, listed here with the institution that could act.

{{TABLE:recommendations}}

## 14. Limitations and information gaps

- **Desk review only.** There were no interviews, surveys or facility visits, and no portal was used with a login. Working status is recorded only where a page displayed it.
- **Programme rules.** A01 and A02 supplement the earlier secondary evidence. The binding state order and the exact age boundary remain unresolved.
- **Outstanding checks.** The 23 original questions and four further project questions are tracked in Annex D. Published descriptions do not certify a successful transaction.
- **Outcomes.** Medicine availability, referral times and patient satisfaction would require a separate field study.

## 15. AI assistance and manual verification

We used ChatGPT to cross-check the report, source references, data tables and prototype test results. The work was also checked manually. AI tools assisted with drafting, coding and testing. The team takes responsibility for the final content and conclusions.

## 16. References

### Public evidence reviewed on 29 December 2026

{{updates}}

### Baseline register

Each entry gives its source ID and the verification status recorded in the source register.

{{REFERENCES}}

\pagebreak

## Annex A. Source register summary

{{TABLE:sources_counts}}

## Annex B. Comparison matrix: cell status by case

{{TABLE:status_counts}}

## Annex C. Decision log (current decisions)

{{TABLE:decisions}}

## Annex D. Review of the 27 information gaps

{{TABLE:gaps}}

## Annex E. Files in this package

{{TABLE:files}}
