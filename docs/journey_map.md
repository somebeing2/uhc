# Diabetes follow-up pathway in Karnataka

See the [public evidence review](../research/verification_update.md) for A01 and A02. The source table retains its 17 December classifications.

Current and proposed maps are editable Mermaid files: docs/maps/fig8_KA_diabetes_pathway_current.mmd and docs/maps/fig9_KA_diabetes_pathway_proposed.mmd (PNG renders beside them; rebuild with python scripts/build_figures.py). The app's Patient journey page draws the same steps from data/pathway.csv.

## Current pathway (what sources show)

```mermaid
%%{init: {'theme':'default','flowchart':{'htmlLabels':true,'wrappingWidth':420}}}%%
flowchart TD
%% Figure 8. Diabetes follow-up pathway in Karnataka (current state). Transcribed from Report v1.0, Figure 8.
A["1 Screening at home<br/>14 conditions including diabetes [A01, A02]"] --> B["2 Blood pressure and glucose recorded<br/>data entered in NCD portal by CHO [S08 secondary]<br/>Citizen digital access: none found [S08 not found]"]
B --> C["3 Diagnosis at Ayushman Arogya Mandir<br/>free medicines started [S08 secondary]"]
C --> D["4 Routine follow-up<br/>interval and refill rule not found [S08 not found]<br/>Citizen digital access: none found [S08 not found]"]
D --> E["5 Complication suspected<br/>referral to taluk or district hospital [S06 official]"]
E --> F["6 Hospitalisation under AB-ArK<br/>Aadhaar and PDS card, referral for private care [S02, S05 official]<br/>Citizen digital access: state status tracking unconfirmed [S01 not found]"]
F --> G["7 Discharge and return to AAM<br/>linkage between records not found [S08 not found]"]
```

## Step table

| Step | What happens | Citizen digital access | Gap | Proposed change | Evidence | Sources |
|---|---|---|---|---|---|---|
| P1 Screening at home | ASHA visits for household screening including diabetes and high blood pressure | None found; visit initiated by the health system | Confirm exact age threshold and how to request a visit | I1 publish order and rules; I2 screening slip | Verified (secondary) / Not found | S07;S08;S29;S30 |
| P2 Recording and diagnosis | BP and glucose recorded; CHO or PHCO enters data in the NCD portal; diagnosis at AAM | None found; result may be told at the visit | Record held by staff only; patient gets no record | I2 slip with result and next date; I3 one identifier | Verified (official) for volumes; secondary for steps | S06;S08 |
| P3 Free medicines at AAM | Treatment starts at the Ayushman Arogya Mandir; medicines free | None found | - | I1 published refill rule | Verified (secondary) | S08 |
| P4 Routine follow-up | Progress monitored; local visit, refill and referral rules unconfirmed | None found: no booking, refill or record view | State follow-up rules unconfirmed | I1 publish follow-up rules; I4 assisted-first follow-up channel | Not found | S08;S45 |
| P5 Complication and referral | Referral to taluk or district hospital; 31 district and 347 CHC NCD clinics | None found | Local referral criteria unconfirmed | I3 identifier on the referral slip | Verified (official) | S06 |
| P6 Hospital treatment under AB-ArK | Aadhaar and PDS card; e-KYC; ArKID; cover up to Rs 5 lakh per family per year; private care needs referral and Aadhaar authentication | ArKID status and cover view unconfirmed | Confirm access to balance, claims and grievances | I5 citizen view of ArKID and cover; grievance receipt and time limit | Verified (official) / Not found | S01;S02;S04;S05 |
| P7 Discharge and return to AAM | Patient returns to the AAM for continued care | None found | No published link between the two records | I3 discharge summary linked to the community record | Not found | S08;S44 |

## Proposed pathway (group recommendations I1-I5)

```mermaid
%%{init: {'theme':'default','flowchart':{'htmlLabels':true,'wrappingWidth':420}}}%%
flowchart TD
%% Figure 9. Proposed diabetes follow-up pathway in Karnataka (future state, PROPOSAL - not implemented).
%% Each change cites the recommendation (R) and the improvement (I) in the group brief. Nothing here is current practice.
A["1 Screening at home by ASHA [S08 secondary]<br/><b>Change I2:</b> household receives a printed or SMS screening slip with result and next date (R6)"] --> B["2 Record in NCD portal by CHO [S06 official]<br/><b>Change I3:</b> one patient identifier recorded at screening (R7)"]
B --> C["3 Diagnosis and free medicines at AAM [S08 secondary]<br/><b>Change I1:</b> published follow-up rule: review interval, refill rule, referral criteria (R1, R6)"]
C --> D["4 Routine follow-up<br/><b>Change I4:</b> assisted channel first - ASHA, AAM, 104 phone; citizen view of next date and medicines where possible"]
D --> E["5 Complication: referral to taluk or district hospital [S06 official]<br/><b>Change I3:</b> referral slip carries the same identifier"]
E --> F["6 Hospitalisation under AB-ArK [S01, S02 official]<br/><b>Change I5:</b> citizen can check ArKID and remaining cover; grievance receipt and time limit (R3, R8)"]
F --> G["7 Discharge and return to AAM<br/><b>Change I3:</b> discharge summary linked to the community record; AAM follow-up date set"]
G --> C
```

Safety: the prototype never diagnoses, interprets readings or chooses a hospital. Emergency: 108.
