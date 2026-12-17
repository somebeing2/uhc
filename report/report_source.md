# Inclusive UHC and Digital Access: Maternal and Newborn Care Navigation in Rural Karnataka

**Group A - South Region Internship | Consolidated report**

Prepared by: Kevin Joseph (interim project coordinator) on behalf of Group A (Sathyanarayana V - assigned team leader, unavailable; Kevin Joseph; Athul Krishna V K)

Date: 17 December 2026 | Repository: https://github.com/somebeing2/uhc (branch kevin-project)

Status: draft for supervisor review. Items marked "Needs confirmation" or "Not located" are listed in Annex D and Section 12.

{{PAGEBREAK}}

## 1. Executive summary

This report asks how a woman in a defined rural Karnataka setting can move from recognising a pregnancy or newborn health need to receiving appropriate care, using the benefits she is entitled to, completing referrals and continuing follow-up - including when she has little or no digital access. We chose **maternal and newborn care through government services** as the pathway and **rural Raichur district** as the setting, and we compared **two benefits - Janani Shishu Suraksha Karyakram (JSSK) and Janani Suraksha Yojana (JSY) - across Karnataka, Kerala and Tamil Nadu** using the same eleven fields for each.

All evidence was gathered from sources opened on 17 December 2026 and recorded in a source register of 24 entries with a verification status for each (Verified, Needs confirmation, Not located). We kept programme design (what guidelines and portals say) separate from implementation (what surveys and administrative data show).

**Key findings.**

1. **Coverage in Karnataka is high at state level but uneven.** NFHS-6 (2023-24) reports 98.3% institutional births and 93.2% of mothers receiving postnatal care within two days in rural Karnataka, yet only 77.3% of rural mothers had a first-trimester check-up. In NFHS-5 (2019-20), Raichur was among the four weakest of 30 districts on institutional births (88.9%), early postnatal care (76.1%), out-of-pocket spending per public-facility delivery (Rs 6,277) and household insurance coverage (17.8%). These district values come from a secondary transcription and need confirmation against the official fact sheet.
2. **JSSK design is similar across the three states, but state detail differs.** Karnataka's official portal lists free normal and caesarean delivery, medicines, tests, meals for 2 days (normal) or 7 days (caesarean) and a free vehicle home. Kerala's JSSK page adds meals for 3 days after normal delivery, an outpatient fee waiver and care to 42 days, but states newborn coverage to 30 days rather than the national "sick infants up to one year". Tamil Nadu runs a dedicated JSSK-102 drop-back fleet.
3. **JSY is a small, conditional cash benefit with the same national amounts in all three states** (Rs 700 rural, Rs 600 urban, Rs 500 home delivery for BPL/SC/ST women in High Performing States). Rules on age and documents differ between sources, and we could not locate a payment-tracking route in any state. Tamil Nadu adds a much larger state scheme (Dr. Muthulakshmi Reddy Maternity Benefit Scheme, Rs 18,000 for a first pregnancy).
4. **Digital access is uneven.** Tamil Nadu offers online self-registration for an RCH ID through PICME with a helpdesk; Kerala has the DISHA 1056 helpline. For Karnataka we found no online application or tracker for JSSK or JSY - the official route is the ASHA worker or the nearest health centre medical officer. Assisted routes are therefore the main route, not a fallback.
5. **Five failure points** stand out: late registration, referrals not completed, out-of-pocket spending despite free care, unclear JSY documents and payment status, and missed postnatal follow-up.

**What we built.** A Streamlit prototype with 10 source-linked navigation records, a structured JSSK/JSY three-state comparison, a journey view, an administrative referral checklist, an offline-first help list and an indicators page. It never diagnoses or chooses a facility. Nineteen automated tests and five synthetic walkthroughs pass.

**Main recommendations.** Confirm district data and conflicting rules with NHM Karnataka; publish JSSK entitlements and a grievance route at facilities in Kannada; give women a way to check JSY payment status through ASHAs or SMS; strengthen closed-loop referral and discharge-to-ASHA handover; and test the prototype with real users only after supervisor and ethics approval.

## 2. Introduction and research question

Universal health coverage means people can use the services they need without financial hardship. For pregnant women and newborns in India, the public system offers free care and cash support through national programmes delivered by states. The question for this project is practical: can a woman actually find and use these services and benefits, step by step, and what support exists when she cannot use a smartphone or the internet?

**Main research question.** How can a person in a defined Karnataka setting move from recognising a maternal or newborn health need to receiving appropriate care, accessing relevant benefits, completing referrals and continuing follow-up, while receiving support when digital access is difficult?

**Sub-questions.**

- What are the steps of the maternal and newborn pathway in the setting, and who helps at each step?
- What do JSSK and JSY offer in Karnataka, Kerala and Tamil Nadu, and how do their rules and access routes differ?
- Where does the pathway break down, according to available evidence?
- What online and assisted routes exist, and how can a simple tool point people to them safely?

**Team and roles.** Sathyanarayana V was assigned as team leader (UHC service access and continuity) but was unavailable during this work. Kevin Joseph acted as interim coordinator (digital access to benefits) and completed the package, including the pathway and continuity sections originally assigned to the leader. Athul Krishna V K built the starter prototype. Section 15 and Annex F give the contribution record.

## 3. Scope, setting and pathway

**Pathway.** Maternal and newborn care through government services: recognising a pregnancy or newborn need, registration, antenatal care, risk identification and referral, delivery and benefits, postnatal and newborn care, and benefit receipt with continuing follow-up (stages J1-J7).

**Setting: rural Raichur district, Karnataka (provisional, decision DEC02).** We first used a state-level setting (earlier decision on the main branch) and then compared Karnataka districts using NFHS-5 district indicators. Raichur ranks among the four weakest of 30 districts on four indicators that matter for this pathway:

{{TABLE:raichur}}

Kalaburagi and Yadgir were close alternatives. Because the district values come from a machine-readable transcription of the official fact sheets (S02) rather than the official PDF, the choice is **provisional and needs supervisor confirmation** (gap G01). As a cross-check, the Karnataka state totals in the same transcription match the NFHS-5 column printed in the official NFHS-6 fact sheet (for example, 4+ ANC visits 70.9%, institutional births 97.0%, public-facility births 64.8%).

**Benefits compared (decisions DEC03-DEC04).** Exactly two: **JSSK** (free delivery and newborn care in public facilities, an in-kind entitlement) and **JSY** (conditional cash assistance for institutional delivery). Both operate in all three states and sit directly on the delivery step. Tamil Nadu's Dr. Muthulakshmi Reddy Maternity Benefit Scheme and the central PMMVY are recorded as context in the "state variation" field rather than as a third benefit, because a state-only scheme cannot be compared across three states with identical fields.

**Out of scope.** Clinical protocols, private-sector care, named facility directories (no verified list was available), and real-user research.

## 4. Methods and evidence rules

**Approach.** Desk review of official sources, structured extraction into CSV tables, and a prototype built on those tables. All sources were opened on 17 December 2026.

**Source hierarchy.** (1) Official surveys - NFHS-6 India and State Fact Sheets (IIPS, May 2026); (2) parliamentary answers and PIB releases from the Ministry of Health and Family Welfare; (3) state government and NHM portals and budget documents for Karnataka, Kerala and Tamil Nadu; (4) international reports (WHO); (5) news reports, used only as context and labelled.

**Verification status.** *Verified* - opened and the claim found in the source. *Needs confirmation* - secondary source, outdated page, conflicting statement, or a page we could not open fully. *Not located* - no official source found. Every record, comparison cell and indicator carries one of these.

**Design versus implementation.** Each evidence item is labelled as programme design (rules and entitlements) or implementation (survey outcomes, administrative counts, spending). We do not treat a rule on a portal as proof that it is delivered.

**What we did not do.** We did not invent facilities, eligibility rules, amounts, contacts, interviews or test results. Where a fact was not found, the cell says so. The national NHM portal (nhm.gov.in) did not respond during the session, so national design is cited from PIB and Lok Sabha answers (S04-S07) and the NHM pages are logged as Needs confirmation (S20-S22).

**Data handling.** The starter repository had two indicator files with conflicting values (for example Kerala 4+ ANC 78.6% versus 81.3% in the fact sheet). We rebuilt a single indicator table directly from the NFHS-6 fact-sheet PDF (decision DEC06).

**Use of AI.** Kevin Joseph used an AI assistant to retrieve and read sources, draft text and write code. All figures in this report trace to a source in Annex A; the team remains responsible for checking them.

## 5. Findings: programme design versus implementation

### 5.1 State outcomes (implementation)

{{TABLE:state_indicators}}

Three patterns matter for the pathway. First, nearly all births are institutional in all three states, but the share in public facilities differs widely - 58.1% in Karnataka (68.4% rural), 34.3% in Kerala and 63.6% in Tamil Nadu - which affects how many women JSSK can reach. Second, early antenatal care is the weakest step: nearly one in five Karnataka mothers and more than one in four Tamil Nadu mothers missed a first-trimester check-up. Third, Karnataka improved sharply between NFHS-5 and NFHS-6 on 4+ ANC visits (70.9% to 84.5%) and early postnatal care (87.4% to 93.6%), so district baselines from NFHS-5 may overstate current gaps.

### 5.2 Programme design (what the rules say)

Nationally, JSSK entitles every pregnant woman delivering in a public health institution to free delivery including caesarean section, with free drugs, consumables, diet, diagnostics, transport and blood, and similar entitlements for sick infants up to one year (S04, PIB, 7 August 2026). JSY is a conditional cash transfer promoting institutional delivery (S05). In High Performing States - which include Karnataka, Kerala and Tamil Nadu because they are not on the Low Performing States list - JSY pays Rs 700 in rural and Rs 600 in urban areas to BPL/SC/ST women delivering in government or accredited private facilities, regardless of age and number of children, and Rs 500 for a BPL home delivery (S06, Lok Sabha answer, 4 April 2025). Other national supports on the pathway are PMSMA (a free specialist check-up on the 9th of every month), Extended PMSMA for high-risk women with extra ASHA-accompanied visits, SUMAN (assured, respectful no-cost care) and ASHA incentives for detecting postpartum danger signs (S04).

### 5.3 Where design and implementation diverge

- **Free care, but spending persists.** Despite JSSK, NFHS-5 recorded average out-of-pocket spending of Rs 4,954 per public-facility delivery in Karnataka and Rs 6,277 in Raichur (S02, needs confirmation). Our evidence does not show what the money was spent on.
- **Universal entitlement, but means-test papers listed.** Karnataka's portal lists a BPL card among documents for JSSK, which nationally has no income test (S08 vs S04). This may be a portal summary error or a local practice; it needs confirmation (G03).
- **Reach is large in absolute terms.** In 2024-25, JSSK benefited 5,10,341 pregnant women and 69,750 sick infants in Karnataka, 4,76,211 and 25,662 in Kerala, and 13,68,660 and 74,477 in Tamil Nadu (S07). These are counts, not coverage rates.
- **Conflicting rules over time.** Kerala's JSY page (2020) requires BPL women to be aged 19 or over; the 2025 national statement says "regardless of age" (S14 vs S06).

## 6. Journey map and detailed pathway

Figure 1 is the one-page journey map. Each stage shows what the person needs, who helps in person, the digital route, the benefit touchpoint and the main failure risk. The Mermaid source and the detailed table are in docs/journey_map.md.

{{IMAGE:docs/journey_map.png}}

*Figure 1. One-page journey map for rural Raichur (generated from data/pathway.csv).*

{{TABLE:pathway}}

## 7. Five failure points and improvements

{{TABLE:failures}}

These failure points are hypotheses supported by indicators and design gaps, not findings from users. F2 in particular lacks implementation data for Karnataka (gap G10) and should be reviewed by the team leader's continuity workstream.

## 8. Benefit comparison: JSSK and JSY in three states

The comparison uses eleven identical fields for each benefit and state: who it is for, what you get, conditions, documents, in-person route, online route, transport, status tracking, grievance route, state variation and implementation evidence. The full table with sources is in data/benefit_comparison.csv and research/benefit_comparison_wide.csv; the prototype renders it on the "Benefit comparison" page. The summary below shows the key fields.

### 8.1 JSSK (free delivery and newborn care)

{{TABLE:cmp_JSSK}}

### 8.2 JSY (cash assistance for institutional delivery)

{{TABLE:cmp_JSY}}

### 8.3 Verification of the comparison

{{TABLE:cmp_status}}

**Interpretation.** The national design is shared, so the differences are in state detail and delivery: meal days, newborn age limits, transport fleets, and what papers are asked for. The largest difference in financial support comes from Tamil Nadu's state scheme (Rs 18,000 for a first pregnancy, of which Rs 14,000 is cash in three instalments and two nutrition kits worth Rs 2,000 each; S10), not from JSY itself. Across all three states, **status tracking and grievance routes for these benefits were the least documented fields** - a direct barrier for people who cannot visit an office repeatedly.

## 9. Digital access and assisted routes

{{TABLE:help}}

**Karnataka** relies on people: the ASHA worker and the medical officer at the nearest health centre are the official contact for JSY, JSSK and Madilu (S08). The emergency route is 108 Arogya Kavacha, a free service; Karnataka launched a government-owned 108 command centre in May 2026 (S18, news). We could not verify the 104 Arogya Sahayavani page, so 104 is not shown in the prototype.

**Kerala** adds phone help: DISHA 1056 (toll-free health helpline), KANIV 108 for emergencies including maternal and neonatal emergencies, and the Mathruyanam free ride home after delivery in 101 government hospitals.

**Tamil Nadu** is the only state where we located an online maternal route: PICME self-registration for an RCH ID, with a helpdesk number. The RCH ID is issued by the Village or Urban Health Nurse and is needed for birth registration (S12, needs confirmation). The state also runs 24x7 call centres that counselled more than 8.5 lakh high-risk mothers in 2025-26 (S09).

**Implication.** For a rural Raichur woman without a smartphone, the route to benefits is almost entirely assisted. A digital tool helps most when it supports the ASHA and the family (clear checklists, entitlements, phone numbers) rather than replacing them.

## 10. Prototype description

The prototype is a Streamlit web app (app.py) built on Athul Krishna V K's starter and restructured by Kevin Joseph. Logic lives in tested Python modules; content lives in CSV tables generated from the source register.

- **Pages:** Overview; Find help (keyword search over 10 records, with state filter); Patient journey (graph and table); Referral checklist (administrative, only after a clinician has advised referral); Benefit comparison (JSSK/JSY x three states); Get help (in-person and phone routes first when "no smartphone" is ticked); Indicators (NFHS-6 chart and Raichur baseline); Sources and method.
- **Records (10):** R01 registration (Karnataka); R02 antenatal care and PMSMA; R03 if extra care is advised; R04 JSSK Karnataka; R05 JSY Karnataka; R06 108 and Nagu Magu; R07 postnatal follow-up; R08 JSSK Kerala and Mathruyanam; R09 PICME registration (Tamil Nadu); R10 Dr. Muthulakshmi Reddy scheme (context).
- **Safety boundaries:** a safety banner on every page; a boundary message when a query asks for a clinical judgement or a hospital choice; no named facilities (the five synthetic starter facilities are isolated in data/synthetic/ and never loaded); only verified contacts.
- **Accessibility:** plain-language summaries, larger base font, high-contrast navigation with a visible keyboard focus outline, offline-first help ordering. Translation into Kannada, Tamil and Malayalam is still needed (G11).
- **Engineering:** pinned requirements, README with setup, data dictionary, generator scripts and 19 pytest tests including a headless run of every page.

## 11. Testing

**Automated tests (pytest, 17 Dec 2026): 19 passed, 0 failed.** They check that every table loads; there are 6-10 records; every record has valid sources, a status and a date; the source register has complete metadata; every cited source ID exists; indicators have no duplicates; the old duplicate file is gone; the comparison has exactly two benefits with identical fields; synthetic facilities are isolated; offline and online help routes exist and Karnataka 104 is not shown; clinical questions trigger the boundary; search returns the expected records; the referral checklist never selects a destination; and every app page renders headlessly without errors. The app also started with "streamlit run" and answered its health check.

**Synthetic walkthroughs.** Five scenarios were run against the prototype logic and the headless app. These are synthetic personas written by the team, not user research.

{{TABLE:testing}}

In the first run, scenario T1 failed: the query "register pregnancy" returned only the registration record and not the antenatal record. We added "check-up" as a search synonym for "register" (registration and the first check-up happen together in the pathway) and re-ran; all five then passed. The full log with actual outputs is in research/testing_log.md.

## 12. Limitations and information gaps

- **District data:** Raichur values are from a secondary transcription (S02); the official fact sheet could not be opened during the session. The setting decision is provisional.
- **Time lag:** district data are from NFHS-5 (2019-20); state data from NFHS-6 show large improvements since then.
- **National portal unavailable:** nhm.gov.in did not respond; JSSK/JSY guideline pages and the 17th Common Review Mission were not opened.
- **Portal summaries:** several state facts come from portal summaries (for example Karnataka's Yuva Kanaja listing) rather than Government Orders.
- **No primary data:** no interviews, observations or user testing; failure points are evidence-informed hypotheses.
- **Prototype:** keyword search, English only, no facility directory.
- **Team:** the assigned team leader was unavailable; his workstream was completed by the interim coordinator and needs his review.

{{TABLE:gaps}}

## 13. Recommendations

1. **Confirm the evidence base before use (supervisor, NHM Karnataka).** Check Raichur NFHS-5 values against the official fact sheet (G01); confirm whether a BPL card is required for JSSK in Karnataka (G03); confirm Kerala's current JSY age rule and JSSK newborn age limit (G04, G05).
2. **Make entitlements visible where care happens.** Display JSSK entitlements and a named grievance route in Kannada at PHCs, CHCs and the district hospital, and print them on the mother card (addresses F3 and G06).
3. **Give women a way to know whether JSY was paid.** An ASHA-relayed status check or SMS on payment, with one current rule sheet for documents (F4, G02).
4. **Close the loop on referrals and discharge.** Referral slips with destination and date written by staff; feedback to the referring PHC; discharge-to-ASHA handover lists; consider Tamil Nadu's high-risk call-centre model (F2, F5).
5. **Design digital tools around assisted use.** Prioritise ASHA-facing checklists and phone routes; consider a Karnataka self-registration option with VHN/ASHA back-up, as with PICME in Tamil Nadu (F1).
6. **Next steps for the prototype.** Add translations, an official facility list if obtained, and test with real users only after supervisor and ethics approval (G08, G11, G13).

## 14. Conclusion

In rural Raichur the public system's design covers most of the maternal and newborn pathway: free delivery under JSSK, a small JSY cash payment for poorer women, free emergency and drop-back transport, and ASHA support before and after birth. The weak points are at the joins between steps - early registration, completed referrals, spending at the facility, knowing what papers are needed and whether cash was paid, and follow-up after discharge. These are information and support problems as much as service problems, which is why a simple, safe, source-linked tool that works through ASHAs and phone routes - not only online - is a reasonable next step, provided the open evidence questions are settled first.

## 15. Contributions

{{TABLE:contrib}}

The work originally assigned to Sathyanarayana V (pathway, continuity, referral and failure-point analysis, coordination) was completed by Kevin Joseph as interim coordinator because the leader was unavailable. Nothing in this package is attributed to Sathyanarayana V. Kevin Joseph used an AI assistant for source retrieval, drafting and coding and is responsible for the submitted work.

## 16. References

{{TABLE:references}}

{{PAGEBREAK}}

## Annex A. Source register summary

{{TABLE:source_status}}

The full register with sections used, claims supported and limitations is research/source_register.csv.

## Annex B. Evidence matrix

{{TABLE:evidence}}

## Annex C. Decision log

{{TABLE:decisions}}

## Annex D. Indicator table (Raichur and Karnataka rural)

{{TABLE:ind_annex}}

## Annex E. Navigation records in the prototype

{{TABLE:records}}

## Annex F. File list

See FILE_MANIFEST.md in the repository for every file and its purpose.
