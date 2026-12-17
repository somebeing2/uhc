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

{{TABLE:indicators}}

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

{{TABLE:pathway_current}}

The map shows a pathway that is documented at both ends and not in the middle. Steps 1 to 3 rest largely on secondary sources for their rules, though screening volumes are official. Step 4 (routine follow-up) has no published rules at all. At steps 5 and 6 the citizen enters a hospitalisation scheme with a digital back office but no citizen view. At step 7 no source describes how the hospital episode is communicated back to the AAM.

## 7. Failure points

{{TABLE:failures}}

The common thread is information that exists but does not reach the citizen. The NCD portal holds the screening record, and AB-ArK's IT portal holds the hospital episode, but the patient holds neither. A person with limited digital access is not disadvantaged by a missing app; there is no citizen channel for anyone. Their disadvantage is that the assisted routes (ASHA, AAM, helplines) are the only way to learn what the published rules would otherwise say.

## 8. Proposed journey and five prioritised improvements

Figure 2 shows the same seven steps with the proposed changes. Nothing in it is current practice.

![Figure 2. Proposed Karnataka diabetes follow-up pathway (proposal; each change is linked to an improvement I1-I5 and to a recommendation R1-R10).](docs/maps/fig9_KA_diabetes_pathway_proposed.png)

{{TABLE:improvements}}

The improvements are ranked by two tests: how directly they close the gap in the middle of the pathway, and whether they can be done without a new platform. I1 comes first because the other four depend on published rules. I3 comes second because it is the smallest change that makes continuity visible. I2 and I4 serve people with limited digital access directly. I5 builds on the identity checks AB-ArK already runs. Expected effects are hypotheses, not measured results.

## 9. Benefit comparison across Karnataka, Kerala and Tamil Nadu

The full matrix (15 criteria by 6 cases) is in Kevin Joseph's individual workbook and in data/benefit_comparison.csv. The table below summarises the five criteria the task sheet names: eligibility, documents, application channels, assistance and grievance routes. Annex B gives the cell status counts.

{{TABLE:comparison_summary}}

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

{{TABLE:records}}

## 12. Testing

The AI assistant ran all testing on Kevin Joseph's behalf on 17 December 2026; Kevin is to review the results. The tests were automated tests (pytest) and six synthetic walkthroughs; no real users were involved. Any test with real users needs supervisor and, where required, ethics approval first.

{{TABLE:tests}}

Automated tests: 20 passed (data integrity, module logic and a headless run of every app page). They check, among other things, that:

- every cited source ID exists in the register;
- the prototype's cell statuses reproduce the matrix counts (62/16/4/3/5);
- no maternal or synthetic leftovers remain;
- the data template has the same columns as the records.

## 13. Prioritised recommendations

The five improvements in section 8 are the group's priorities for the Karnataka pathway. They draw on ten recommendations in Kevin Joseph's individual report, listed here with the institution that could act.

{{TABLE:recommendations}}

## 14. Limitations and information gaps

- **Desk review only.** There were no interviews, surveys or facility visits, and no portal was used with a login. Working status is recorded only where a page displayed it.
- **Secondary evidence for Gruha Arogya.** Thirteen of its 26 evidence rows rest on a news report or a social media post, including the age threshold and disease list. Any conclusion about who the programme reaches should be read with that limit.
- **Unresolved items.** 23 verification items remain open (20 still open, 1 partly closed, 1 closed as a conflict, 1 new as of 4 December; 9 re-examined on 17 December). Five matrix cells are conflicts. The G.O. 560 order text is unread. Annex D lists the gaps.
- **Design, not outcomes.** The brief cannot say whether medicines are available, whether referrals are timely, or whether patients are satisfied.
- **Pathway assessment.** The leader's part of the work (pathway assessment, maps and improvements) was drafted by the AI assistant on Kevin Joseph's behalf because the leader was unavailable. It has not yet been reviewed by Sathyanarayana V.

## 15. Contributions and AI disclosure

{{TABLE:contrib}}

Group approval alone does not establish individual completion (task sheet, Schedule row 22). Each member's contribution is therefore stated separately above, and Athul Krishna V K and Sathyanarayana V have yet to review their entries.

## 16. References

Each entry ends with its source ID and its status in the merged register (research/source_register.csv).

{{REFERENCES}}

\pagebreak

## Annex A. Source register summary

{{TABLE:sources_counts}}

## Annex B. Comparison matrix: cell status by case

{{TABLE:status_counts}}

## Annex C. Decision log (current decisions)

{{TABLE:decisions}}

## Annex D. Information gaps (open)

{{TABLE:gaps}}

## Annex E. Files in this package

{{TABLE:files}}
