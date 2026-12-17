# One-page journey map - maternal and newborn care, rural Raichur (Karnataka)

Setting: rural Raichur district, Karnataka (decision DEC02; district values from NFHS-5 need confirmation, gap G01). Pathway: maternal and newborn care through government services. Figure: `docs/journey_map.png` / `journey_map.svg` (generated from `data/pathway.csv` by `scripts/build_figures.py`).

```mermaid
flowchart LR
    J1["J1: Recognise pregnancy or newborn need"] --> J2["J2: Register pregnancy"]
    J2 --> J3["J3: Antenatal care"] --> J4["J4: Risk identification and referral"]
    J4 --> J5["J5: Delivery and benefits (JSSK, JSY)"] --> J6["J6: Postnatal and newborn care"]
    J6 --> J7["J7: Benefit receipt and continuing follow-up"]
    H["Assisted route at every stage: ASHA / ANM / VHN-UHN / health centre; emergency 108"]
    H -.-> J2 & J4 & J5 & J6
    F1(["F1 late registration"]) -.- J2
    F2(["F2 referral not completed"]) -.- J4
    F3(["F3 out-of-pocket despite JSSK"]) -.- J5
    F4(["F4 JSY documents / payment unclear"]) -.- J7
    F5(["F5 postnatal follow-up missed"]) -.- J6
```

![Journey map](journey_map.svg)

## Detailed pathway table
| Stage | What the person needs | Who helps in person | Digital route | Benefit touchpoint | Evidence point | Main failure risk | Sources |
|---|---|---|---|---|---|---|---|
| J1 Recognise pregnancy or newborn need | Know that early contact matters and whom to contact | Family; ASHA; Anganwadi worker | None required | None yet | Rural Karnataka first-trimester ANC 77.3% (NFHS-6) | Delay in first contact | S01, S08 |
| J2 Register pregnancy | Registration and mother/MCP card (Karnataka) or RCH ID (Tamil Nadu) | ASHA; ANM/medical officer; VHN/UHN (TN) | PICME self-registration (TN only located) | Mother card is a stated condition for JSY/JSSK/Madilu (KA) | MCP card among registered pregnancies: KA 97.6%, Raichur 97.1% (NFHS-5, needs confirmation) | Late or missing registration blocks benefits | S08, S11, S12, S01, S02 |
| J3 Antenatal care | Regular check-ups incl. PMSMA day | ANM; medical officer; ASHA | None located for booking | PMSMA free specialist check-up | 4+ ANC visits: rural KA 81.9% (NFHS-6); Raichur 67.5% (NFHS-5, needs confirmation) | Missed visits; distance; cost of travel | S04, S01, S02 |
| J4 Risk identification and referral | Clinician-decided referral with clear destination, date and transport | Referring medical officer; ASHA accompaniment; 108 | TN call centres for high-risk mothers; no Karnataka maternal referral app located | JSSK covers referral transport (national design) | No district referral-completion data located | Referral not completed; unclear destination; no feedback | S04, S09, S08 |
| J5 Delivery and benefits | Free delivery (JSSK) and cash assistance if eligible (JSY) | Hospital staff; ASHA; medical officer | No online claim located in KA | JSSK entitlements; JSY Rs 700/600; Madilu kit; Nagu Magu | Raichur institutional births 88.9%, OOP Rs 6,277 per public-facility delivery (NFHS-5, needs confirmation) | Out-of-pocket spending despite free-care design; eligibility/document confusion; payment not tracked | S08, S06, S02 |
| J6 Postnatal and newborn care | Check-ups within 2 days and follow-up visits | ASHA home visits; ANM | None located | Drop-back transport; newborn JSSK entitlements | Mother PNC within 2 days: rural KA 93.2% (NFHS-6); Raichur 76.1% (NFHS-5, needs confirmation) | Missed follow-up after discharge | S04, S01, S02 |
| J7 Benefit receipt and continuing follow-up | Confirm cash received; immunisation and later contacts | ASHA; ANM; Anganwadi | PICME tracking (TN); no KA JSY tracker located | JSY payment; PMMVY (central); MRMBS (TN) | No payment-timeliness data located | Unknown payment status; no grievance route | S06, S04, S10, S11 |

## Reading the map
- **Offline first.** At every stage the located route is a person (ASHA, ANM, VHN/UHN, medical officer) or a phone number (108). Karnataka has no online benefit application or tracker that we could locate (E25), so assisted routes are the main route, not a fallback.
- **Benefits sit at J5 and J7.** JSSK is used at the facility during delivery; JSY cash depends on eligibility papers prepared earlier (mother card, BPL card) and is paid afterwards.
- **The app never decides clinical steps.** J4 (risk and referral) is clinician-led; the prototype only gives an administrative checklist after a referral has been advised.
