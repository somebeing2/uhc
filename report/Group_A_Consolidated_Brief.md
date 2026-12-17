# Group A: Inclusive UHC and Digital Access
## Consolidated Brief – Maternal and Newborn Healthcare Pathway

**South Region Internship**  
**Prepared by:** Kevin Joseph (interim project coordinator)  
**With starter prototype by:** Athul Krishna V K  
**Team leader:** Sathyanarayana V (unavailable at time of preparation)  
**Date:** 17 December 2026  
**Working repository:** https://github.com/somebeing2/uhc

---

## Executive Summary

This package examines how a pregnant woman in a defined Karnataka public-facility setting can move from recognising a maternal or newborn health need to receiving appropriate care, accessing benefits, completing referrals and continuing follow-up, with support when digital access is difficult.

**Setting:** Government public health facilities under the National Health Mission in Karnataka (state-level NFHS-6 indicators used as verified context; no unsubstantiated district or real facility directory claimed).

**Pathway:** Pregnancy registration → antenatal care → risk identification and clinician-led referral → delivery and benefit access → postnatal maternal and newborn follow-up.

**Two benefits compared:**  
1. Janani Shishu Suraksha Karyakram (JSSK) – free in-kind entitlements.  
2. Janani Suraksha Yojana (JSY) – conditional cash assistance.

Both are national programmes implemented in Karnataka, Kerala and Tamil Nadu. Karnataka, Kerala and Tamil Nadu are High Performing States under JSY.

**Key verified findings:**  
- NFHS-6 shows strong institutional delivery coverage in Karnataka (98.7%), Kerala and Tamil Nadu, with improvements in ANC completeness.  
- JSSK design provides free delivery (including caesarean), drugs, diagnostics, diet, blood and transport in public facilities for pregnant women and sick infants up to one year.  
- JSY provides cash assistance linked to institutional delivery; exact current amounts and processes require latest state Government Orders (left blank here).  
- Digital systems (e.g., PICME in Tamil Nadu, ORS under AB-PMJAY CM’s ARK in Karnataka) can improve tracking but create exclusion risks for users with limited digital access.  
- Assisted/offline routes through ASHA/ANM/VHN and facility help desks are essential and documented in programme design.

**Five prioritised recommendations** address clearer next-step information, stronger referral handoffs, entitlement awareness, postnatal continuity, and digital inclusion. The Streamlit prototype provides source-linked navigation without clinical decision-making.

All claims are linked to the source register. Unsupported values remain blank. Synthetic facilities are not presented as real.

---

## 1. Scope, Users and Methods

**Main question:** How can a person in a defined Karnataka setting move from recognising a maternal or newborn health need to receiving appropriate care, accessing relevant benefits, completing referrals and continuing follow-up, while receiving support when digital access is difficult?

**Intended users:** Pregnant women and families seeking public-facility care; frontline workers (ASHA, ANM); facility staff providing information; supervisors reviewing the package.

**Methods:** Desk review of official NHM, state programme pages, NFHS fact sheets, WHO case study and Common Review Mission report. Structured comparison using identical fields. No interviews or primary data collection. Verification status recorded for every substantive claim.

**Exclusions:** Clinical diagnosis, risk scoring, facility capacity claims, unverified phone numbers or cash amounts.

---

## 2. Karnataka Care Pathway

### Stage 1: Pregnancy identification and registration
- **User goal:** Confirm pregnancy and register early.  
- **Action:** Contact ASHA/ANM or PHC.  
- **Information/documents:** MCP card issued.  
- **Responsible:** ASHA, ANM, PHC.  
- **Online:** State/NHM information pages.  
- **Assisted/offline:** Direct contact with frontline worker.  
- **Source:** SRC003, SRC001. Verification: Verified (programme design and survey coverage).

### Stage 2: Antenatal care
- **User goal:** Complete recommended ANC contacts, tests and supplements.  
- **NFHS-6 context (Karnataka):** 84.5% at least four ANC visits; 82.4% first-trimester ANC (SRC001).  
- **Source:** SRC001, SRC003.

### Stage 3: Risk identification and clinician-led referral
- **User goal:** Be referred appropriately if risk is identified by clinician.  
- **Note:** Tool explains administrative steps only; never assesses risk or selects destination.  
- **Example:** WHO-documented ORS under AB-PMJAY CM’s ARK (SRC005).  
- **Source:** SRC005, SRC003.

### Stage 4: Delivery and benefit access
- **User goal:** Deliver in appropriate facility and access JSSK/JSY.  
- **NFHS-6 (Karnataka):** 98.7% institutional births (SRC001).  
- **Source:** SRC001, SRC004, SRC010.

### Stage 5: Postnatal maternal and newborn follow-up
- **User goal:** Complete postnatal checks and newborn care.  
- **Source:** SRC003, SRC001.

**Five major failure points and practical improvements:**  
1. Incomplete ANC despite high institutional delivery → Clearer ANC schedule communication via ASHA and facility.  
2. Unclear referral destination or transport → Referral checklist (clinician documents reason; administrative confirmation of destination and transport).  
3. Low awareness of free JSSK entitlements → Plain-language entitlement cards with source links and “confirm locally” note.  
4. Weak postnatal continuity → Discharge checklist and ASHA home-visit reminder.  
5. Digital exclusion → Explicit offline route on every screen of the navigation tool.

---

## 3. Two-Benefit Comparison

See `research/benefit_comparison_matrix.csv` for the full identical-field comparison across Karnataka, Kerala and Tamil Nadu.

**Summary:**  
- JSSK is clearer and more universal (all public-facility deliveries).  
- JSY eligibility is narrower in these High Performing States and requires confirmation of current amounts/documents.  
- Tamil Nadu’s PICME provides stronger digital tracking for registration.  
- All three states have documented assisted routes through frontline workers.  
- No ranking of states is made; differences are descriptive and evidence-linked.

---

## 4. Digital Inclusion

Documented barriers include device ownership, connectivity, literacy, language, OTP dependence and intermediary reliance. Assisted/offline alternatives exist in programme design (ASHA/ANM/facility help desk). Where specific disability or multilingual materials were not located, the gap is recorded rather than invented.

---

## 5. Prototype

The Streamlit application (starter by Athul Krishna V K; data and comparison enhancements by interim coordinator) provides:  
- Service and benefit search.  
- Patient journey overview.  
- Structured two-benefit comparison (JSSK and JSY).  
- Referral-navigation guidance (administrative only).  
- Source links and verification status.  
- Synthetic test scenarios.  

Safety notice is displayed. Synthetic facilities are isolated. 6–10 source-linked records are available in the data files.

---

## 6. Synthetic Testing

Four scenarios tested via walkthrough of the prototype data and logic (not clinical validation):  
1. Rural first pregnancy seeking registration/ANC – next action clear (contact ASHA/PHC).  
2. Clinician-advised high-risk assessment – tool directs to local facility confirmation; does not assess risk.  
3. Kerala user asking what JSSK generally covers – entitlements listed with source and “confirm locally”.  
4. Tamil Nadu user asking about pregnancy registration/tracking – PICME mentioned with offline VHN alternative.  

Understandability is high for administrative steps. Missing information (exact JSY amounts, live contacts) is explicitly flagged.

---

## 7. Five Recommendations

Each states problem, evidence, action, responsible institution, users, implementation level, short-term action, longer-term action, risk and indicator.

1. **Clear next-step directory** – Problem: Users do not know where to start. Evidence: Pathway stages. Action: Plain-language service map. Responsible: District health office / NHM. Short-term: Update prototype and facility notice boards. Indicator: Proportion of users who can name next contact.  
2. **Referral handoff checklist** – Problem: Unclear destination/transport. Evidence: WHO ORS challenges. Action: Administrative checklist. Responsible: Facility in-charge.  
3. **Entitlement awareness** – Problem: JSSK/JSY poorly understood. Evidence: Comparison matrix. Action: Source-linked plain-language cards. Responsible: ASHA programme / facility.  
4. **Postnatal continuity** – Problem: Follow-up gaps. Evidence: NFHS postnatal indicators. Action: Discharge checklist. Responsible: Delivery facility + ASHA.  
5. **Digital inclusion** – Problem: Exclusion risk. Evidence: PICME/ORS notes. Action: Always show offline route. Responsible: Prototype maintainers and frontline workers.

---

## 8. Limitations

- Desk research only; no primary facility audit or user interviews.  
- Exact current JSY amounts and some operational details marked “Needs confirmation”.  
- No real facility directory.  
- State-level indicators do not prove local implementation.

---

## 9. References

See `research/source_register.csv`. All claims carry source_id and verification_status.

---

**Contribution note:** Pathway, continuity and referral sections completed by Kevin Joseph as interim project coordinator because the assigned team leader was unavailable at the time of preparation. Prototype starter by Athul Krishna V K.

**File manifest:** research/*.csv, README.md, app.py (starter), data/*.csv, this brief.
