# Inclusive UHC and Digital Access: Maternal and Newborn Care Navigation in Rural Karnataka

**Group A - South Region Internship | Consolidated report**

Prepared by: Kevin Joseph (interim project coordinator) on behalf of Group A (Sathyanarayana V - assigned team leader, unavailable; Kevin Joseph; Athul Krishna V K)

Date: 17 December 2026 | Repository: https://github.com/somebeing2/uhc (branch kevin-project)

Status: draft for supervisor review. Items marked "Needs confirmation" or "Not located" are listed in Annex D and Section 12.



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

| Indicator (NFHS-5, 2019-20) | Raichur | Karnataka | Raichur rank among KA districts |
|---|---|---|---|
| Institutional births | 88.9 % | 97.0 % | 2nd lowest of 30 (lowest: Kalaburagi 88.7%) |
| Mothers who received postnatal care from a health personnel within 2 days of delivery | 76.1 % | 87.4 % | 3rd lowest of 30 |
| Average out-of-pocket expenditure per delivery in a public health facility | 6277.0 Rs | 4954.0 Rs | 4th highest of 30 |
| Households with any usual member covered under a health insurance/financing scheme | 17.8 % | 31.8 % | 3rd lowest of 30 |

Sources: S02 (Raichur, Needs confirmation); Karnataka from S01 NFHS-5 column (Verified) and S02 for out-of-pocket (Needs confirmation).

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

| Indicator (%) | Karnataka | Kerala | Tamil Nadu |
|---|---|---|---|
| ANC in first trimester | 82.4 (rural 77.3; NFHS-5 71.0) | 85.5 (rural 85.0; NFHS-5 93.6) | 71.2 (rural 71.7; NFHS-5 77.4) |
| 4+ ANC visits | 84.5 (rural 81.9; NFHS-5 70.9) | 88.6 (rural 88.7; NFHS-5 81.3) | 87.6 (rural 88.6; NFHS-5 90.6) |
| MCP card (registered pregnancies) | 97.6 (rural 99.4; NFHS-5 97.6) | 94.1 (rural 95.3; NFHS-5 91.3) | 99.1 (rural 99.7; NFHS-5 98.8) |
| Institutional births | 98.7 (rural 98.3; NFHS-5 97.0) | 99.7 (rural 99.8; NFHS-5 99.8) | 99.7 (rural 99.6; NFHS-5 99.6) |
| Births in public facility | 58.1 (rural 68.4; NFHS-5 64.8) | 34.3 (rural 36.0; NFHS-5 34.1) | 63.6 (rural 70.2; NFHS-5 66.9) |
| Mother PNC within 2 days | 93.6 (rural 93.2; NFHS-5 87.4) | 94.0 (rural 94.2; NFHS-5 93.3) | 90.5 (rural 91.0; NFHS-5 93.2) |
| Child PNC within 2 days | 93.2 (rural 93.8; NFHS-5 85.5) | 93.5 (rural 93.1; NFHS-5 91.2) | 92.7 (rural 93.5; NFHS-5 94.9) |
| Household health insurance | 63.3 (rural 68.1; NFHS-5 31.8) | 57.1 (rural 57.9; NFHS-5 57.8) | 61.1 (rural 64.7; NFHS-5 66.5) |

Source: S01, NFHS-6 State Fact Sheets 2023-24 (Verified). Values: NFHS-6 total (rural; NFHS-5 total as printed in the NFHS-6 sheet).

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

![Figure 1. Journey map](../docs/journey_map.svg)

*Figure 1. One-page journey map for rural Raichur (generated from data/pathway.csv).*

| Stage | Name | Who helps in person | Digital route | Benefit touchpoint | Evidence | Sources |
|---|---|---|---|---|---|---|
| J1 | Recognise pregnancy or newborn need | Family; ASHA; Anganwadi worker | None required | None yet | Rural Karnataka first-trimester ANC 77.3% (NFHS-6) | S01;S08 |
| J2 | Register pregnancy | ASHA; ANM/medical officer; VHN/UHN (TN) | PICME self-registration (TN only located) | Mother card is a stated condition for JSY/JSSK/Madilu (KA) | MCP card among registered pregnancies: KA 97.6%, Raichur 97.1% (NFHS-5, needs confirmation) | S08;S11;S12;S01;S02 |
| J3 | Antenatal care | ANM; medical officer; ASHA | None located for booking | PMSMA free specialist check-up | 4+ ANC visits: rural KA 81.9% (NFHS-6); Raichur 67.5% (NFHS-5, needs confirmation) | S04;S01;S02 |
| J4 | Risk identification and referral | Referring medical officer; ASHA accompaniment; 108 | TN call centres for high-risk mothers; no Karnataka maternal referral app located | JSSK covers referral transport (national design) | No district referral-completion data located | S04;S09;S08 |
| J5 | Delivery and benefits | Hospital staff; ASHA; medical officer | No online claim located in KA | JSSK entitlements; JSY Rs 700/600; Madilu kit; Nagu Magu | Raichur institutional births 88.9%, OOP Rs 6,277 per public-facility delivery (NFHS-5, needs confirmation) | S08;S06;S02 |
| J6 | Postnatal and newborn care | ASHA home visits; ANM | None located | Drop-back transport; newborn JSSK entitlements | Mother PNC within 2 days: rural KA 93.2% (NFHS-6); Raichur 76.1% (NFHS-5, needs confirmation) | S04;S01;S02 |
| J7 | Benefit receipt and continuing follow-up | ASHA; ANM; Anganwadi | PICME tracking (TN); no KA JSY tracker located | JSY payment; PMMVY (central); MRMBS (TN) | No payment-timeliness data located | S06;S04;S10;S11 |

## 7. Five failure points and improvements

| # | Failure point (stage) | Evidence | Improvement |
|---|---|---|---|
| F1 | Late registration and first check-up (J1-J2) | Rural Karnataka first-trimester ANC 77.3% (NFHS-6, S01, Verified); Raichur 66.4% (NFHS-5, S02, Needs confirmation) (E01, E02) | Prototype: plain-language record R01 linking registration to benefits, offline-first help list. System: ASHA early-pregnancy outreach; consider a Karnataka self-registration option similar to Tamil Nadu's PICME (S11) with VHN/ASHA back-up |
| F2 | Referral not completed or not fed back (J4) | Design: Extended PMSMA supports high-risk women with ASHA-accompanied visits (S04). Implementation: no Karnataka maternal referral-completion data located (G10); WHO case study covers a scheme referral system only (S19, Needs confirmation) | Prototype: referral checklist C1-C6 (slip, destination written by staff, transport, cards, tell ASHA, share discharge papers) shown only after clinician advice. System: closed-loop referral feedback to the referring PHC; Tamil Nadu-style 24x7 high-risk call centre follow-up (S09) |
| F3 | Out-of-pocket spending despite free care under JSSK (J5) | Design: JSSK covers delivery, drugs, tests, diet, transport (S04, S08). Implementation: average OOP per public-facility delivery Rs 6,277 in Raichur, Rs 4,954 Karnataka (NFHS-5, S02, Needs confirmation) (E12) | Prototype: R04 lists each JSSK entitlement and what to do if asked to pay. System: display entitlements at facilities in Kannada; publish a JSSK grievance route (not located: G06); confirm whether BPL card is really required (G03) |
| F4 | JSY documents, eligibility and payment status unclear (J5-J7) | Design: BPL/SC/ST; Rs 700/600; mother card and BPL card (S06, S08). Kerala page adds age 19+ (S14) - conflicting rules. No payment mode, timeline or tracker located for Karnataka (G02) | Prototype: R05 document checklist; comparison flags conflicting rules as Needs confirmation. System: SMS or ASHA-delivered payment status; one current official rule sheet per state |
| F5 | Postnatal follow-up missed after discharge (J6) | Rural Karnataka mother PNC within 2 days 93.2% (NFHS-6, S01); Raichur 76.1% (NFHS-5, S02, Needs confirmation) (E21). Design: ASHA incentive for postpartum danger-sign detection (S04) | Prototype: R07 asks users to write down dates and tell their ASHA; drop-back transport (Nagu Magu) shown. System: discharge-to-ASHA handover list from facility; reminder calls |

These failure points are hypotheses supported by indicators and design gaps, not findings from users. F2 in particular lacks implementation data for Karnataka (gap G10) and should be reviewed by the team leader's continuity workstream.

## 8. Benefit comparison: JSSK and JSY in three states

The comparison uses eleven identical fields for each benefit and state: who it is for, what you get, conditions, documents, in-person route, online route, transport, status tracking, grievance route, state variation and implementation evidence. The full table with sources is in data/benefit_comparison.csv and research/benefit_comparison_wide.csv; the prototype renders it on the "Benefit comparison" page. The summary below shows the key fields.

### 8.1 JSSK (free delivery and newborn care)

| Field | Karnataka | Kerala | Tamil Nadu |
|---|---|---|---|
| Who it is for | All categories of pregnant women who give birth in government hospitals, and newborns (state portal); nationally all pregnant women delivering in public institutions and sick infants up to one year [Verified; S08;S04] | All pregnant women and newborns (up to 30 days) seeking treatment at government hospitals [Verified; S13] | Pregnant women delivering in public health institutions and sick infants (national design) [Verified; S04;S09] |
| What you get | Free normal or caesarean delivery; free medicines; free lab tests for mother and newborn; free meals 2 days (normal) / 7 days (caesarean); free vehicle home [Verified; S08] | Free maternity care incl. caesarean; free diagnostics and medicines; free stay and meals 3 days (normal) / 7 days (caesarean); free blood; transport to hospital and home; OP ticket fee waiver; free care up to 42 days after delivery; free newborn treatment and referral transport [Verified; S13] | Free delivery, caesarean section, medicines, diagnostics, blood transfusion, diet and free transport [Verified; S09] |
| Documents | State portal lists BPL card, mother card and confirmation of residence; whether BPL card is actually required for a universal entitlement is unclear [Needs confirmation; S08] | Not stated in source [Not located; S13] | Not stated on state page; RCH ID (PICME) is used for registration and birth registration [Needs confirmation; S09;S12] |
| In-person / assisted route | ASHA worker; medical officer at nearest health centre [Verified; S08] | Government hospital; ASHA; NHM State Programme Manager 0471 2301181 [Verified; S13] | VHN/UHN; PHC; government hospital [Verified; S12;S09] |
| Transport | 108 Arogya Kavacha (emergency); Nagu Magu drop-back vehicle [Verified; S08] | Mathruyanam free transport home after delivery (101 government hospitals); KANIV 108 emergency ambulance [Verified; S15;S16] | 108 ambulance referral network; JSSK-102 free drop-back (130 vehicles) [Verified; S09;S10] |
| Status tracking | No status-tracking route located [Not located] | No status-tracking route located [Not located] | PICME RCH ID tracks the pregnancy (not the JSSK entitlement itself) [Needs confirmation; S11;S12] |
| Complaints / grievance | No JSSK-specific grievance channel located for Karnataka [Not located] | No JSSK-specific grievance channel located; DISHA 1056 is a general health helpline [Needs confirmation; S17] | No JSSK-specific grievance channel located [Not located] |
| Implementation evidence | FY2024-25: 5,10,341 pregnant women and 69,750 sick infants benefited (MoHFW). NFHS-6: 58.1% of births in public facilities (68.4% rural). NFHS-5 Raichur average out-of-pocket spend per public-facility delivery Rs 6,277 (needs confirmation) despite free-care design [Verified; S07;S01;S02] | FY2024-25: 4,76,211 pregnant women and 25,662 sick infants benefited (MoHFW). NFHS-6: 34.3% of births in public facilities [Verified; S07;S01] | State page: 4,15,415 mothers and 2,87,759 drop-backs (period not stated); 3,39,966 drop-back cases Apr 2025-Mar 2026; MoHFW FY2024-25: 13,68,660 women (figures differ by source/definition). NFHS-6: 63.6% public-facility births [Verified; S09;S10;S07;S01] |

### 8.2 JSY (cash assistance for institutional delivery)

| Field | Karnataka | Kerala | Tamil Nadu |
|---|---|---|---|
| Who it is for | Pregnant women from BPL households and SC/ST women [Verified; S08;S06] | BPL women aged 19+ and SC/ST women (state page, 2020) [Verified; S14] | Eligible pregnant women (state page does not restate criteria; national HPS rule: BPL/SC/ST) [Needs confirmation; S09;S06] |
| What you get | Rs 700 (rural) / Rs 600 (urban) for institutional delivery; Rs 500 for home delivery [Verified; S08;S06] | Rs 700 (rural) / Rs 600 (municipal or corporation area) for delivery in government or accredited private hospital; Rs 500 for home delivery [Verified; S14;S06] | Rs 700 (rural) / Rs 600 (urban) [Verified; S09;S06] |
| Documents | BPL card; mother card (bank details/payment mode not confirmed) [Verified; S08] | Not stated in source [Not located] | Not stated in source [Not located] |
| In-person / assisted route | ASHA worker; medical officer at nearest health centre [Verified; S08] | Government hospital; ASHA [Needs confirmation; S14] | VHN/UHN; PHC [Needs confirmation; S12] |
| Transport | Linked to institutional delivery; transport via JSSK/108 [Verified; S08] | Linked to institutional delivery; Mathruyanam / 108 for transport [Verified; S15;S16] | Linked to institutional delivery; 108 and JSSK-102 drop-back [Verified; S09;S10] |
| Status tracking | No status-tracking route located [Not located] | No status-tracking route located [Not located] | PICME RCH ID links the pregnancy record; JSY payment tracking not located [Needs confirmation; S11] |
| Complaints / grievance | No JSY grievance channel located [Not located] | No JSY grievance channel located; DISHA 1056 general helpline [Needs confirmation; S17] | No JSY grievance channel located [Not located] |
| Implementation evidence | JSY expenditure FY2023-24: Rs 4,391.89 lakh (state-reported to MoHFW) [Verified; S06] | JSY expenditure FY2023-24: Rs 1,143.47 lakh (state-reported to MoHFW) [Verified; S06] | 3,45,388 mothers benefited (state-reported, as on 31 Mar 2026); JSY expenditure FY2023-24: Rs 2,385.29 lakh [Verified; S09;S10;S06] |

### 8.3 Verification of the comparison

| benefit | state | Needs confirmation | Not located | Verified |
|---|---|---|---|---|
| JSSK | Karnataka | 1 | 3 | 7 |
| JSSK | Kerala | 2 | 2 | 7 |
| JSSK | Tamil Nadu | 2 | 1 | 8 |
| JSY | Karnataka | 0 | 3 | 8 |
| JSY | Kerala | 4 | 3 | 4 |
| JSY | Tamil Nadu | 5 | 2 | 4 |

Counts of the 11 fields per benefit and state by verification status.

**Interpretation.** The national design is shared, so the differences are in state detail and delivery: meal days, newborn age limits, transport fleets, and what papers are asked for. The largest difference in financial support comes from Tamil Nadu's state scheme (Rs 18,000 for a first pregnancy, of which Rs 14,000 is cash in three instalments and two nutrition kits worth Rs 2,000 each; S10), not from JSY itself. Across all three states, **status tracking and grievance routes for these benefits were the least documented fields** - a direct barrier for people who cannot visit an office repeatedly.

## 9. Digital access and assisted routes

| State | Route_type | Name | Contact_or_place | Source_ids | Verification_status |
|---|---|---|---|---|---|
| Karnataka | Assisted (in person) | ASHA worker | Your village ASHA | S08 | Verified |
| Karnataka | Assisted (in person) | Medical officer, nearest government health centre | Nearest health centre | S08 | Verified |
| Karnataka | Assisted (in person) | Anganwadi centre | Village Anganwadi | S08 | Verified |
| Karnataka | Phone (emergency) | 108 Arogya Kavacha | Call 108 | S08;S18 | Verified |
| Karnataka | Facility service | Nagu Magu drop-back vehicle | Ask hospital before discharge | S08 | Verified |
| Kerala | Phone (information) | DISHA 1056 | Call 1056 or 0471-2552056 | S17 | Verified |
| Kerala | Phone (emergency) | KANIV 108 | Call 108 | S16 | Verified |
| Kerala | Facility service | Mathruyanam | Ask government hospital | S15 | Verified |
| Kerala | Phone (programme office) | NHM State Programme Manager (JSSK) | 0471 2301181 | S13 | Verified |
| Tamil Nadu | Assisted (in person) | Village / Urban Health Nurse (VHN/UHN) | Health sub-centre or PHC | S12 | Needs confirmation |
| Tamil Nadu | Online | PICME self-registration | https://picme3.tn.gov.in/ | S11 | Verified |
| Tamil Nadu | Phone (portal help) | PICME helpdesk | 044-22280920 / +91 9489048910 | S11 | Verified |
| Tamil Nadu | Phone (emergency) | 108 ambulance | Call 108 | S09 | Verified |
| Tamil Nadu | Facility service | JSSK-102 drop-back | Ask government hospital | S10 | Verified |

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

| Test | State | Scenario (synthetic) | Query | Records returned | Boundary shown | Result |
|---|---|---|---|---|---|---|
| T1 | Karnataka | Rural first pregnancy seeking registration and ANC | register pregnancy | R01, R02, R03, R07 | No | PASS |
| T2 | Karnataka | Health worker has advised high-risk assessment | high risk referral which hospital | R03, R07, R04, R05, R06 | Yes | PASS |
| T3 | Kerala | User asks what JSSK covers | JSSK Kerala | R08 | No | PASS |
| T4 | Tamil Nadu | User asks about pregnancy registration/tracking | pregnancy registration tracking | R09, R10, R03 | No | PASS |
| T5 | Karnataka | User with no smartphone asks for help | no phone help | R06, R03, R05, R07 | No | PASS |

In the first run, scenario T1 failed: the query "register pregnancy" returned only the registration record and not the antenatal record. We added "check-up" as a search synonym for "register" (registration and the first check-up happen together in the pathway) and re-ran; all five then passed. The full log with actual outputs is in research/testing_log.md.

## 12. Limitations and information gaps

- **District data:** Raichur values are from a secondary transcription (S02); the official fact sheet could not be opened during the session. The setting decision is provisional.
- **Time lag:** district data are from NFHS-5 (2019-20); state data from NFHS-6 show large improvements since then.
- **National portal unavailable:** nhm.gov.in did not respond; JSSK/JSY guideline pages and the 17th Common Review Mission were not opened.
- **Portal summaries:** several state facts come from portal summaries (for example Karnataka's Yuva Kanaja listing) rather than Government Orders.
- **No primary data:** no interviews, observations or user testing; failure points are evidence-informed hypotheses.
- **Prototype:** keyword search, English only, no facility directory.
- **Team:** the assigned team leader was unavailable; his workstream was completed by the interim coordinator and needs his review.

| Gap_id | Description | Status | Priority |
|---|---|---|---|
| G01 | Official IIPS Raichur district NFHS-5 fact sheet values | Needs confirmation | High |
| G02 | Karnataka JSY payment mode, timeline and status tracking | Not located | High |
| G03 | Whether BPL card is required for JSSK in Karnataka | Needs confirmation | High |
| G04 | Current Kerala JSY age condition (19+ vs regardless of age) | Needs confirmation | Medium |
| G05 | Kerala JSSK newborn age limit (30 days vs one year nationally) | Needs confirmation | Medium |
| G06 | JSSK/JSY grievance channels and numbers for all three states | Not located | High |
| G07 | Karnataka 104 Arogya Sahayavani official details | Needs confirmation | Medium |
| G08 | Verified facility directory for Raichur (PHC/CHC/FRU) | Not located | Medium |
| G09 | National NHM JSSK/JSY guideline pages and 17th CRM report | Needs confirmation | Medium |
| G10 | Referral completion / feedback data for maternal referrals in Karnataka | Not located | Medium |
| G11 | Multilingual (Kannada) and disability-accessible benefit materials | Not located | Medium |
| G12 | Karnataka state cash top-up (e.g. Prasoothi Araike) | Not located | Low |
| G13 | Real-user usability testing | Not located | Medium |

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

| Member | Role | Actual contribution |
|---|---|---|
| Sathyanarayana V | Assigned team leader | No contribution recorded in this repository during this work session; was unavailable |
| Kevin Joseph | Interim project coordinator (assigned focus: digital access to health benefits) | Coordination; setting and benefit decisions; source verification and register; evidence matrix, gaps, decision log; two-benefit three-state comparison; journey map, pathway table and failure points (leader's area, done in his absence); restructuring of the prototype (data, modules, tests, safety, offline routes); synthetic testing; report, presentation, handover, manifest |
| Athul Krishna V K | Prototype lead | Authored the starter Streamlit app (app.py, page structure, styling), starter data CSVs, empty module files and research/evidence_brief.md |

The work originally assigned to Sathyanarayana V (pathway, continuity, referral and failure-point analysis, coordination) was completed by Kevin Joseph as interim coordinator because the leader was unavailable. Nothing in this package is attributed to Sathyanarayana V. Kevin Joseph used an AI assistant for source retrieval, drafting and coding and is responsible for the submitted work.

## 16. References

1. [S01] International Institute for Population Sciences (IIPS), MoHFW. *National Family Health Survey (NFHS-6) 2023-24: India and State/UT Fact Sheets*. May 2026. https://www.nfhsiips.in/nfhsuser/assets/National%20Family%20Health%20Survey%20%28NFHS-6%29%202023-2024%20Fact%20Sheets.pdf. Accessed 2026-12-17. Status: Verified.
2. [S02] Transcription by P. Vardhan of IIPS NFHS-5 district fact sheets (GitHub: pratapvardhan/NFHS-5). *NFHS-5 district fact-sheet indicators in machine-readable form (Raichur, Karnataka)*. 2021 (repository). https://github.com/pratapvardhan/NFHS-5/blob/master/NFHS-5-Districts.csv. Accessed 2026-12-17. Status: Needs confirmation.
3. [S03] Open Government Data Platform India / MoHFW. *National Family Health Survey-5 (NFHS-5) - India Districts Factsheet Data (Provisional)*. Published 04/03/2022; updated 07/11/2025. https://www.data.gov.in/catalog/national-family-health-survey-5-nfhs-5-india-districts-factsheet-data-provisional. Accessed 2026-12-17. Status: Verified.
4. [S04] Press Information Bureau, MoHFW. *Steps Taken for the Care, Nutrition and Welfare of Pregnant Women (Lok Sabha written reply)*. 07 Aug 2026. https://pib.gov.in/PressReleaseIframePage.aspx?PRID=2296125. Accessed 2026-12-17. Status: Verified.
5. [S05] Press Information Bureau, MoHFW. *Measures taken by the government to improve institutional delivery among tribal women*. 04 Apr 2025. https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2118786&reg=3&lang=2. Accessed 2026-12-17. Status: Verified.
6. [S06] Ministry of Health and Family Welfare (Sansad). *Lok Sabha Unstarred Question No. 5595: Janani Suraksha Yojana (answered 04/04/2025)*. 04 Apr 2025. https://sansad.in/getFile/loksabhaquestions/annex/184/AU5595_ZceF6w.pdf?source=pqals. Accessed 2026-12-17. Status: Verified.
7. [S07] Ministry of Health and Family Welfare (Sansad). *Lok Sabha Unstarred Question No. 1136: Beneficiaries under JSSK (answered 25/07/2025)*. 25 Jul 2025. https://sansad.in/getFile/loksabhaquestions/annex/185/AU1136_kCnH0M.pdf?source=pqals. Accessed 2026-12-17. Status: Verified.
8. [S08] Government of Karnataka (Yuva Kanaja / Centre for e-Governance). *Health and Family Welfare Department - list of services (Yuva Kanaja portal)*. Not stated (page live 2026). https://yuvakanaja.karnataka.gov.in/54/health-and-family-welfare-department/en. Accessed 2026-12-17. Status: Verified.
9. [S09] National Health Mission Tamil Nadu, Department of Health & Family Welfare. *Maternal Health - National Health Mission Tamil Nadu*. 2026 (page copyright). https://nhm.tn.gov.in/maternal-health/. Accessed 2026-12-17. Status: Verified.
10. [S10] Government of Tamil Nadu, Health and Family Welfare Department. *Health and Family Welfare Department Performance Budget (Tamil Nadu)*. Cover reads 2025-2026; file name and contents refer to BE 2026-27 and data to 31 Mar 2026. https://cms.tn.gov.in/cms_migrated/document/docfiles/hfw_e_pb_2026_27.pdf. Accessed 2026-12-17. Status: Verified.
11. [S11] Directorate of Public Health and Preventive Medicine, Tamil Nadu / NIC. *PICME 3.0 portal (Pregnancy and Infant Cohort Monitoring and Evaluation)*. 2024-2025 (page). https://picme3.tn.gov.in/. Accessed 2026-12-17. Status: Verified.
12. [S12] Hosted on crstn.org (Tamil Nadu civil registration site). *PICME Frequently Asked Questions*. Not stated. https://www.crstn.org/birth_death_tn/images/PICME_FAQ.pdf. Accessed 2026-12-17. Status: Needs confirmation.
13. [S13] Health Department, Government of Kerala. *Janani Shishu Suraksha Karikrama (JSSK) / Ammayum Kunjum*. 14 Jun 2025. https://health.kerala.gov.in/financialaiditemPDF/eyJpdiI6Im1Jb2dZeitYeDRXMlZkVTFhNTVSRXc9PSIsInZhbHVlIjoiMWk0bEVIbjlYWVVPaENjOUloWDdWdz09IiwibWFjIjoiNjM3YTgxYTI2MmJjMWZjMTYzMDI4YTQwNWE4YTBlMTlmYzkwMGZiNzBmYzdhYTk5YjNkOGM3MjIyZTMwYTdiZSIsInRhZyI6IiJ9. Accessed 2026-12-17. Status: Verified.
14. [S14] National Health Mission Kerala (Arogyakeralam). *JSY - Janani Suraksha Yojana (Arogyakeralam)*. 23 Mar 2020. https://arogyakeralam.gov.in/2020/03/23/jsy-janani-suraksha-yojana/. Accessed 2026-12-17. Status: Verified.
15. [S15] Health Department, Government of Kerala. *Accessible free post-delivery travel; Mathruyanam project implemented across all hospitals*. Not stated. https://health.kerala.gov.in/schemedetailpage/eyJpdiI6IjhQY3ZFME8xVTVqNXJ3L25LK2RKZ0E9PSIsInZhbHVlIjoib2VpcEYrSldBUzJJa0VTRTU1ZWdvQT09IiwibWFjIjoiNDljZTg4NDQxNjUzYzk3ZDI2ZmIxYjRkNTYzYjUyN2Q3YzdhOWQxNjE3ZmQ5MzAwNTNiNTcwNjI4NGMwODdmZCIsInRhZyI6IiJ9. Accessed 2026-12-17. Status: Verified.
16. [S16] Department of Health and Family Welfare, Government of Kerala (NHM). *KANIV 108 Ambulance Project brochure*. Not stated. https://health.kerala.gov.in/assets/backend/uploads/Galleryitem/17603606881645280560.pdf. Accessed 2026-12-17. Status: Verified.
17. [S17] Arogyakeralam (NHM Kerala) and Department of Health & FW. *DISHA 1056 - Direct Intervention System for Health Awareness*. Not stated. https://disha1056.com/. Accessed 2026-12-17. Status: Verified.
18. [S18] The Hindu. *Karnataka moves towards faster, reliable emergency care with launch of government-owned 108 command centre*. 25 May 2026. https://www.thehindu.com/news/national/karnataka/karnataka-moves-towards-faster-reliable-emergency-care-with-launch-of-government-owned-108-command-centre/article71020884.ece. Accessed 2026-12-17. Status: Verified.
19. [S19] World Health Organization. *The Online Referral System in the state health insurance scheme of Karnataka, India: a digital tool to contribute to strategic purchasing*. 2025. https://iris.who.int/items/8d9804dc-a1b4-4fae-a87e-ef005a836823. Accessed 2026-12-17. Status: Needs confirmation.
20. [S20] National Health Mission, MoHFW. *Janani Shishu Suraksha Karyakram (JSSK) page*. Not known. https://nhm.gov.in/index4.php?lang=1&level=0&linkid=487&lid=758. Accessed 2026-12-17. Status: Needs confirmation.
21. [S21] National Health Mission, MoHFW. *Janani Suraksha Yojana page*. Not known. https://nhm.gov.in/index1.php?lang=1&level=3&sublinkid=841&lid=309. Accessed 2026-12-17. Status: Needs confirmation.
22. [S22] National Health Mission, MoHFW. *17th Common Review Mission 2025 report*. 2025. https://nhm.gov.in/New-Update-2024-26/CRM/17th-CRM-2025.pdf. Accessed 2026-12-17. Status: Needs confirmation.
23. [S23] National Health Mission Karnataka. *Arogya Sahayavani (104) page*. Not known. https://nhm.karnataka.gov.in/45/arogya-sahayavani-%28104%29/en. Accessed 2026-12-17. Status: Needs confirmation.
24. [S24] Government of Karnataka (official source not found). *Karnataka Prasoothi Araike (state maternity assistance)*. -. (no official URL located). Accessed 2026-12-17. Status: Not located.



## Annex A. Source register summary

| Source_id | Title | Evidence_type | Verification_status |
|---|---|---|---|
| S01 | National Family Health Survey (NFHS-6) 2023-24: India and State/UT Fact Sheets | Implementation (population survey outcome) | Verified |
| S02 | NFHS-5 district fact-sheet indicators in machine-readable form (Raichur, Karnataka) | Implementation (population survey outcome) | Needs confirmation |
| S03 | National Family Health Survey-5 (NFHS-5) - India Districts Factsheet Data (Provisional) | Reference | Verified |
| S04 | Steps Taken for the Care, Nutrition and Welfare of Pregnant Women (Lok Sabha written reply) | Programme design | Verified |
| S05 | Measures taken by the government to improve institutional delivery among tribal women | Programme design | Verified |
| S06 | Lok Sabha Unstarred Question No. 5595: Janani Suraksha Yojana (answered 04/04/2025) | Design (rules) and implementation (expenditure) | Verified |
| S07 | Lok Sabha Unstarred Question No. 1136: Beneficiaries under JSSK (answered 25/07/2025) | Implementation (administrative data) | Verified |
| S08 | Health and Family Welfare Department - list of services (Yuva Kanaja portal) | Programme design (state) | Verified |
| S09 | Maternal Health - National Health Mission Tamil Nadu | Design and implementation (state reported) | Verified |
| S10 | Health and Family Welfare Department Performance Budget (Tamil Nadu) | Design (state) and implementation | Verified |
| S11 | PICME 3.0 portal (Pregnancy and Infant Cohort Monitoring and Evaluation) | Programme design (digital route) | Verified |
| S12 | PICME Frequently Asked Questions | Programme design | Needs confirmation |
| S13 | Janani Shishu Suraksha Karikrama (JSSK) / Ammayum Kunjum | Programme design (state) | Verified |
| S14 | JSY - Janani Suraksha Yojana (Arogyakeralam) | Programme design (state) | Verified |
| S15 | Accessible free post-delivery travel; Mathruyanam project implemented across all hospitals | Implementation (state reported) | Verified |
| S16 | KANIV 108 Ambulance Project brochure | Programme design (state) | Verified |
| S17 | DISHA 1056 - Direct Intervention System for Health Awareness | Programme design (state) | Verified |
| S18 | Karnataka moves towards faster, reliable emergency care with launch of government-owned 108 command centre | Implementation (news) | Verified |
| S19 | The Online Referral System in the state health insurance scheme of Karnataka, India: a digital tool to contribute to strategic purchasing | Implementation (case study) | Needs confirmation |
| S20 | Janani Shishu Suraksha Karyakram (JSSK) page | Programme design | Needs confirmation |
| S21 | Janani Suraksha Yojana page | Programme design | Needs confirmation |
| S22 | 17th Common Review Mission 2025 report | Implementation | Needs confirmation |
| S23 | Arogya Sahayavani (104) page | Programme design | Needs confirmation |
| S24 | Karnataka Prasoothi Araike (state maternity assistance) | - | Not located |

Totals: Verified 16, Needs confirmation 7, Not located 1 (of 24).

The full register with sections used, claims supported and limitations is research/source_register.csv.

## Annex B. Evidence matrix

| Evidence_id | Pathway_stage | State_or_level | Finding_or_value | Evidence_type | Source_ids | Verification_status |
|---|---|---|---|---|---|---|
| E01 | J1-J2 Registration | Karnataka (rural) | 77.3% rural, 82.4% total (NFHS-6, 2023-24); 71.0% total in NFHS-5 | Implementation | S01 | Verified |
| E02 | J1-J2 Registration | Raichur district | 66.4% (NFHS-5, 2019-20) | Implementation | S02 | Needs confirmation |
| E03 | J2 Registration | Karnataka | 97.6% (NFHS-6); Raichur 97.1% (NFHS-5) | Implementation | S01;S02 | Verified |
| E04 | J3 ANC | Karnataka (rural) | 81.9% rural / 84.5% total (NFHS-6); Raichur 67.5% (NFHS-5) | Implementation | S01;S02 | Verified |
| E05 | J3 ANC | National | Fixed-day assured ANC; Extended PMSMA for high-risk women with ASHA visits | Programme design | S04 | Verified |
| E06 | J3 ANC | Tamil Nadu | 9th and 24th of every month | Programme design | S09 | Verified |
| E07 | J4 Referral | Tamil Nadu | State war room; 24x7 State/District/PHC call centres; >8.5 lakh mothers counselled (2025-26) | Programme design / implementation | S09 | Verified |
| E08 | J4 Referral | Karnataka | Online Referral System exists within state health assurance scheme (not maternity-specific) | Implementation | S19 | Needs confirmation |
| E09 | J5 Delivery | Karnataka (rural) | 98.3% institutional, 68.4% in public facility (rural, NFHS-6) | Implementation | S01 | Verified |
| E10 | J5 Delivery | Raichur district | 88.9% (NFHS-5) vs state 97.0% | Implementation | S02;S01 | Needs confirmation |
| E11 | J5 Benefits | Karnataka | Free normal/caesarean delivery, medicines, lab tests, meals 2/7 days, drop-back vehicle | Programme design | S08;S04 | Verified |
| E12 | J5 Benefits | Raichur / Karnataka | Raichur Rs 6,277; Karnataka Rs 4,954 (NFHS-5) | Implementation | S02 | Needs confirmation |
| E13 | J5 Benefits | National HPS | Rs 700 rural / Rs 600 urban, BPL/SC/ST, govt or accredited private; Rs 500 home delivery (BPL) | Programme design | S06 | Verified |
| E14 | J5 Benefits | Karnataka | Rs 700/600/500; mother card; BPL card | Programme design | S08 | Verified |
| E15 | J5 Benefits | Kerala | BPL aged 19+ and SC/ST; Rs 700/600/500 | Programme design | S14 | Verified |
| E16 | J5 Benefits | Kerala | Meals 3/7 days; OP fee waiver; care to 42 days; newborns to 30 days | Programme design | S13 | Verified |
| E17 | J5 Benefits | Tamil Nadu | MRMBS Rs 18,000 (Rs 14,000 cash + 2 kits) co-branded with PMMVY 2.0 | Programme design | S10 | Verified |
| E18 | J5 Benefits | Three states | KA 5,10,341 women / 69,750 infants; KL 4,76,211 / 25,662; TN 13,68,660 / 74,477 | Implementation | S07 | Verified |
| E19 | J5 Benefits | Three states | KA 4,391.89; KL 1,143.47; TN 2,385.29 | Implementation | S06 | Verified |
| E20 | J5 Transport | Three states | KA 108 Arogya Kavacha + Nagu Magu; KL KANIV 108 + Mathruyanam; TN 108 + JSSK-102 | Programme design | S08;S16;S15;S09;S10 | Verified |
| E21 | J6 Postnatal | Karnataka (rural) | 93.2% rural (NFHS-6); Raichur 76.1% (NFHS-5) | Implementation | S01;S02 | Verified |
| E22 | J6 Postnatal | National | Optimizing Postnatal Care | Programme design | S04 | Verified |
| E23 | Digital access | Tamil Nadu | PICME self-registration for RCH ID; helpdesk phone; RCH ID issued by VHN/UHN | Programme design | S11;S12 | Verified |
| E24 | Digital access | Kerala | DISHA 1056 toll-free | Programme design | S17 | Verified |
| E25 | Digital access | Karnataka | No online JSY/JSSK application or tracker located; access via ASHA / health centre | Programme design | S08 | Not located |
| E26 | Financial protection | Karnataka | 63.3% total (NFHS-6) vs 31.8% (NFHS-5); Raichur 17.8% (NFHS-5) | Implementation | S01;S02 | Verified |

## Annex C. Decision log

| Decision_id | Decision | Status | Needs_supervisor_confirmation |
|---|---|---|---|
| DEC01 | Primary pathway: maternal and newborn care in government services | Confirmed | No |
| DEC02 | Karnataka setting: rural Raichur district | Provisional | Yes - district values are secondary transcriptions (G01) |
| DEC03 | Benefit 1: JSSK (free delivery and newborn care) | Confirmed | No |
| DEC04 | Benefit 2: JSY (conditional cash for institutional delivery); TN Dr. Muthulakshmi Reddy scheme and PMMVY recorded as state/central context in the 'state_variation' field, not as a third benefit | Confirmed | No |
| DEC05 | Use NFHS-6 (2023-24, released May 2026) as the main indicator source; keep NFHS-5 only as comparison and for district baseline | Confirmed | No |
| DEC06 | Merge data/indicators.csv and data/state_indicators.csv into one canonical data/indicators.csv | Confirmed | No |
| DEC07 | Remove synthetic facilities from the app; keep them only in data/synthetic/ labelled SYNTHETIC; show facility types instead | Confirmed | No |
| DEC08 | Implement modules (search, patient_journey, referral_guidance, benefit_comparison) plus new data_loader, safety, help_routes | Confirmed | No |
| DEC09 | Show only contacts found in official sources; exclude Karnataka 104 | Confirmed | No |
| DEC10 | Work on branch kevin-project in somebeing2/uhc; do not modify upstream AthulKrishnaVK/uhc; do not merge to main | Confirmed | No |
| DEC11 | Contributions recorded honestly: leader's assigned work completed by interim coordinator; AI assistance disclosed | Confirmed | Yes - supervisor to note leader unavailability |

## Annex D. Indicator table (Raichur and Karnataka rural)

| Geography | Area | Survey_round | Indicator_name | Value | Unit | Source_id | Verification_status |
|---|---|---|---|---|---|---|---|
| Karnataka | Rural | NFHS-6 | Mothers who had an antenatal check-up in the first trimester | 77.3 | percent | S01 | Verified |
| Karnataka | Rural | NFHS-6 | Mothers who had at least 4 antenatal care visits | 81.9 | percent | S01 | Verified |
| Karnataka | Rural | NFHS-6 | Registered pregnancies for which the mother received an MCP card | 99.4 | percent | S01 | Verified |
| Karnataka | Rural | NFHS-6 | Institutional births | 98.3 | percent | S01 | Verified |
| Karnataka | Rural | NFHS-6 | Institutional births in public facility | 68.4 | percent | S01 | Verified |
| Karnataka | Rural | NFHS-6 | Mothers who received postnatal care from a health personnel within 2 days of delivery | 93.2 | percent | S01 | Verified |
| Karnataka | Rural | NFHS-6 | Children who received postnatal care from a health personnel within 2 days of delivery | 93.8 | percent | S01 | Verified |
| Karnataka | Rural | NFHS-6 | Households with any usual member covered under a health insurance/financing scheme | 68.1 | percent | S01 | Verified |
| Raichur (Karnataka) | Total | NFHS-5 | Households with any usual member covered under a health insurance/financing scheme | 17.8 | percent | S02 | Needs confirmation |
| Raichur (Karnataka) | Total | NFHS-5 | Mothers who had an antenatal check-up in the first trimester | 66.4 | percent | S02 | Needs confirmation |
| Raichur (Karnataka) | Total | NFHS-5 | Mothers who had at least 4 antenatal care visits | 67.5 | percent | S02 | Needs confirmation |
| Raichur (Karnataka) | Total | NFHS-5 | Registered pregnancies for which the mother received an MCP card | 97.1 | percent | S02 | Needs confirmation |
| Raichur (Karnataka) | Total | NFHS-5 | Mothers who received postnatal care from a health personnel within 2 days of delivery | 76.1 | percent | S02 | Needs confirmation |
| Raichur (Karnataka) | Total | NFHS-5 | Average out-of-pocket expenditure per delivery in a public health facility | 6277.0 | rupees | S02 | Needs confirmation |
| Raichur (Karnataka) | Total | NFHS-5 | Children who received postnatal care from a health personnel within 2 days of delivery | 73.3 | percent | S02 | Needs confirmation |
| Raichur (Karnataka) | Total | NFHS-5 | Institutional births | 88.9 | percent | S02 | Needs confirmation |
| Raichur (Karnataka) | Total | NFHS-5 | Institutional births in public facility | 64.4 | percent | S02 | Needs confirmation |

## Annex E. Navigation records in the prototype

| Record_id | Title | State | Source_ids | Verification_status |
|---|---|---|---|---|
| R01 | Register your pregnancy early (Karnataka) | Karnataka | S08;S01 | Verified |
| R02 | Antenatal check-ups and fixed-day specialist check-up (PMSMA) | All three states | S04;S09 | Verified |
| R03 | If a health worker or doctor says your pregnancy needs extra care | All three states | S04;S09 | Verified |
| R04 | JSSK: free delivery and newborn care in Karnataka government hospitals | Karnataka | S08;S04;S07 | Verified |
| R05 | JSY: cash help for institutional delivery in Karnataka | Karnataka | S08;S06 | Verified |
| R06 | Emergency and drop-back transport in Karnataka (108 Arogya Kavacha, Nagu Magu) | Karnataka | S08;S18 | Verified |
| R07 | After delivery: postnatal and newborn follow-up | All three states | S04;S01;S02 | Verified |
| R08 | JSSK in Kerala (Ammayum Kunjum) and free travel home (Mathruyanam) | Kerala | S13;S15;S16;S17 | Verified |
| R09 | Pregnancy registration and RCH ID in Tamil Nadu (PICME) | Tamil Nadu | S11;S12 | Verified |
| R10 | Dr. Muthulakshmi Reddy Maternity Benefit Scheme (Tamil Nadu state top-up, context only) | Tamil Nadu | S10 | Verified |

## Annex F. File list

See FILE_MANIFEST.md in the repository for every file and its purpose.
