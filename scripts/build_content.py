"""Builds the prototype content tables in data/ from verified sources in research/source_register.csv.
Edit the lists below, re-run, then run pytest. Never add an amount, rule or contact that is not in a cited source."""
import csv, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
D = ROOT/"data"
def write(name, header, rows):
    with open(D/name,"w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(header); w.writerows(rows)
    print(name, len(rows))

# ---------------------------------------------------------------- navigation records (6-10)
REC_H=["record_id","title","state","journey_stage","plain_language_summary","what_you_can_do","offline_assisted_route","online_route","documents_to_ask_about","safety_note","source_ids","last_verified","verification_status","evidence_type"]
SAFE="This tool does not diagnose or choose a hospital. Follow your ASHA, ANM or doctor. In an emergency call 108."
REC=[
["R01","Register your pregnancy early (Karnataka)","Karnataka","J2 Registration","Pregnancy services and benefits in Karnataka are reached through your local ASHA worker and the nearest government health centre. The state lists the department 'mother card' as a requirement for JSY, JSSK and Madilu.","Tell your ASHA worker or visit the nearest government health centre and ask to register the pregnancy and receive the mother card.","ASHA worker; medical officer at nearest health centre","No online self-registration route located for Karnataka","Mother card (issued after registration); BPL card for JSY",SAFE,"S08;S01","2026-12-17","Verified","Programme design"],
["R02","Antenatal check-ups and fixed-day specialist check-up (PMSMA)","All three states","J3 Antenatal care","Under PMSMA, pregnant women get a free check-up by a specialist or medical officer on the 9th of every month at participating public facilities. Tamil Nadu reports PMSMA clinics on the 9th and 24th.","Ask your ASHA/ANM or health centre which facility holds the PMSMA day and keep your mother/MCP card updated at each visit.","ASHA; ANM; health centre","None located for booking","Mother/MCP card",SAFE,"S04;S09","2026-12-17","Verified","Programme design"],
["R03","If a health worker or doctor says your pregnancy needs extra care","All three states","J4 Risk identification and referral","Only a health worker or doctor can decide that a pregnancy is high-risk and where to refer. National Extended PMSMA supports high-risk women with extra ASHA-accompanied visits. Tamil Nadu runs 24x7 call centres that counsel high-risk mothers.","Keep the referral slip, ask the staff for the receiving facility name, date and transport, and take your card and reports. Use the referral checklist in this app.","ASHA (accompaniment); referring medical officer; 108 in emergencies","Tamil Nadu call-centre number not stated in source","Referral slip; mother/MCP card; test reports",SAFE,"S04;S09","2026-12-17","Verified","Programme design"],
["R04","JSSK: free delivery and newborn care in Karnataka government hospitals","Karnataka","J5 Delivery and benefits","Normal or caesarean delivery is free in government hospitals, with free medicines, free lab tests for mother and newborn, free meals (2 days after normal delivery, 7 days after caesarean) and a free vehicle home (Nagu Magu).","If you are asked to pay for medicines, tests, food or transport in a government hospital, ask the medical officer about JSSK entitlements.","Medical officer at nearest health centre; ASHA","No online claim (entitlement is given at the facility)","Mother card (state portal also lists BPL card and residence proof; national design is universal - confirm locally)",SAFE,"S08;S04;S07","2026-12-17","Verified","Programme design"],
["R05","JSY: cash help for institutional delivery in Karnataka","Karnataka","J5 Delivery and benefits","Karnataka is a 'High Performing State' for JSY. BPL and SC/ST women receive Rs 700 (rural) or Rs 600 (urban) for delivery in a government or accredited private facility, or Rs 500 for a home delivery.","Ask your ASHA or medical officer before delivery whether you are eligible and what papers and bank details are needed.","ASHA; medical officer at nearest health centre","No online application or status tracker located for Karnataka JSY","Mother card; BPL card (SC/ST proof where relevant - confirm); bank details (payment mode not confirmed)",SAFE,"S08;S06","2026-12-17","Verified","Programme design"],
["R06","Emergency and drop-back transport in Karnataka (108 Arogya Kavacha, Nagu Magu)","Karnataka","J5 Delivery and benefits","108 Arogya Kavacha is a free emergency ambulance service in Karnataka. Nagu Magu is a free vehicle that takes mothers and treated infants home from hospital.","In an emergency call 108. Before discharge, ask the hospital about the Nagu Magu drop-back vehicle.","108 phone call; hospital staff; ASHA","None needed (phone)","None stated",SAFE,"S08;S18","2026-12-17","Verified","Programme design"],
["R07","After delivery: postnatal and newborn follow-up","All three states","J6 Postnatal and newborn care","National policy incentivises ASHAs to identify danger signs in mothers after delivery and help with referral. Check-ups in the first days after birth matter: in Raichur, NFHS-5 recorded 76.1% of mothers receiving postnatal care within 2 days (value needs confirmation).","Before leaving hospital, write down your follow-up dates and tell your ASHA you are home. Seek care immediately if a health worker has told you about danger signs.","ASHA home visit; ANM; health centre","None located","Discharge summary; mother/MCP card; newborn immunisation card",SAFE,"S04;S01;S02","2026-12-17","Verified","Programme design"],
["R08","JSSK in Kerala (Ammayum Kunjum) and free travel home (Mathruyanam)","Kerala","J5 Delivery and benefits","Kerala's JSSK gives free maternity care in government hospitals including caesarean, tests, medicines, stay and meals (3 days normal, 7 days caesarean), blood, transport both ways, OP fee waiver and care up to 42 days after delivery; newborns up to 30 days get free treatment. Mathruyanam provides free transport home after delivery.","Ask the government hospital about JSSK and Mathruyanam. For information call DISHA 1056; in an emergency call 108 (KANIV).","Government hospital; ASHA; DISHA 1056; NHM State Programme Manager 0471 2301181","DISHA 1056 helpline (phone)","Not stated in source",SAFE,"S13;S15;S16;S17","2026-12-17","Verified","Programme design"],
["R09","Pregnancy registration and RCH ID in Tamil Nadu (PICME)","Tamil Nadu","J2 Registration","In Tamil Nadu each pregnancy is registered and given an RCH ID through the Village or Urban Health Nurse (VHN/UHN); the PICME portal also offers self-registration. The RCH ID is needed later for birth registration.","Meet your VHN/UHN at the health sub-centre or PHC, or use PICME self-registration. For portal problems call the PICME helpdesk 044-22280920.","VHN/UHN at health sub-centre or PHC; PICME helpdesk 044-22280920 / 9489048910","https://picme3.tn.gov.in/ (self-registration for RCH ID)","Not stated on home page; confirm with VHN/UHN",SAFE,"S11;S12","2026-12-17","Verified","Programme design"],
["R10","Dr. Muthulakshmi Reddy Maternity Benefit Scheme (Tamil Nadu state top-up, context only)","Tamil Nadu","J5 Delivery and benefits","Tamil Nadu's state maternity scheme (co-branded with PMMVY 2.0) totals Rs 18,000 for a first pregnancy: two nutrition kits worth Rs 2,000 each (3rd and 6th month) and Rs 14,000 cash in three instalments to the bank account. Amounts differ for later births.","Ask your VHN/UHN about eligibility and the instalment schedule after registering in PICME.","VHN/UHN; PHC","Not located","Bank account; RCH ID (confirm)",SAFE,"S10","2026-12-17","Verified","Programme design"],
]
write("navigation_records.csv",REC_H,REC)

# ---------------------------------------------------------------- two-benefit x three-state comparison (identical fields)
FIELDS=["intended_population","entitlement_or_amount","eligibility_conditions","documents","offline_assisted_route","online_route","transport_link","status_tracking","grievance_route","state_variation","implementation_evidence"]
CMP_H=["benefit","state","field","value","evidence_type","verification_status","source_ids"]
V,N,X="Verified","Needs confirmation","Not located"
C={
("JSSK","Karnataka"):[
 ("All categories of pregnant women who give birth in government hospitals, and newborns (state portal); nationally all pregnant women delivering in public institutions and sick infants up to one year","Programme design",V,"S08;S04"),
 ("Free normal or caesarean delivery; free medicines; free lab tests for mother and newborn; free meals 2 days (normal) / 7 days (caesarean); free vehicle home","Programme design",V,"S08"),
 ("No income test in national design; state portal says 'holding a mother card issued by the department'","Programme design",V,"S08;S04"),
 ("State portal lists BPL card, mother card and confirmation of residence; whether BPL card is actually required for a universal entitlement is unclear","Programme design",N,"S08"),
 ("ASHA worker; medical officer at nearest health centre","Programme design",V,"S08"),
 ("No online application; entitlement delivered at facility","Programme design",X,""),
 ("108 Arogya Kavacha (emergency); Nagu Magu drop-back vehicle","Programme design",V,"S08"),
 ("No status-tracking route located","Programme design",X,""),
 ("No JSSK-specific grievance channel located for Karnataka","Programme design",X,""),
 ("Meal days stated (2/7); Madilu 19-item kit is a separate state in-kind support","Programme design",V,"S08"),
 ("FY2024-25: 5,10,341 pregnant women and 69,750 sick infants benefited (MoHFW). NFHS-6: 58.1% of births in public facilities (68.4% rural). NFHS-5 Raichur average out-of-pocket spend per public-facility delivery Rs 6,277 (needs confirmation) despite free-care design","Implementation",V,"S07;S01;S02")],
("JSSK","Kerala"):[
 ("All pregnant women and newborns (up to 30 days) seeking treatment at government hospitals","Programme design",V,"S13"),
 ("Free maternity care incl. caesarean; free diagnostics and medicines; free stay and meals 3 days (normal) / 7 days (caesarean); free blood; transport to hospital and home; OP ticket fee waiver; free care up to 42 days after delivery; free newborn treatment and referral transport","Programme design",V,"S13"),
 ("Use of government hospital; no income test stated","Programme design",V,"S13"),
 ("Not stated in source","Programme design",X,"S13"),
 ("Government hospital; ASHA; NHM State Programme Manager 0471 2301181","Programme design",V,"S13"),
 ("No online application; DISHA 1056 phone helpline for information","Programme design",V,"S17"),
 ("Mathruyanam free transport home after delivery (101 government hospitals); KANIV 108 emergency ambulance","Programme design",V,"S15;S16"),
 ("No status-tracking route located","Programme design",X,""),
 ("No JSSK-specific grievance channel located; DISHA 1056 is a general health helpline","Programme design",N,"S17"),
 ("Newborn coverage stated as up to 30 days versus national sick infants up to one year; meals 3 days (normal)","Programme design",N,"S13;S04"),
 ("FY2024-25: 4,76,211 pregnant women and 25,662 sick infants benefited (MoHFW). NFHS-6: 34.3% of births in public facilities","Implementation",V,"S07;S01")],
("JSSK","Tamil Nadu"):[
 ("Pregnant women delivering in public health institutions and sick infants (national design)","Programme design",V,"S04;S09"),
 ("Free delivery, caesarean section, medicines, diagnostics, blood transfusion, diet and free transport","Programme design",V,"S09"),
 ("No income test in national design","Programme design",V,"S04"),
 ("Not stated on state page; RCH ID (PICME) is used for registration and birth registration","Programme design",N,"S09;S12"),
 ("VHN/UHN; PHC; government hospital","Programme design",V,"S12;S09"),
 ("No online JSSK application; PICME used for pregnancy registration and tracking","Programme design",V,"S11"),
 ("108 ambulance referral network; JSSK-102 free drop-back (130 vehicles)","Programme design",V,"S09;S10"),
 ("PICME RCH ID tracks the pregnancy (not the JSSK entitlement itself)","Programme design",N,"S11;S12"),
 ("No JSSK-specific grievance channel located","Programme design",X,""),
 ("Dedicated 102-JSSK drop-back fleet; 24x7 call centres for high-risk mothers","Programme design",V,"S10;S09"),
 ("State page: 4,15,415 mothers and 2,87,759 drop-backs (period not stated); 3,39,966 drop-back cases Apr 2025-Mar 2026; MoHFW FY2024-25: 13,68,660 women (figures differ by source/definition). NFHS-6: 63.6% public-facility births","Implementation",V,"S09;S10;S07;S01")],
("JSY","Karnataka"):[
 ("Pregnant women from BPL households and SC/ST women","Programme design",V,"S08;S06"),
 ("Rs 700 (rural) / Rs 600 (urban) for institutional delivery; Rs 500 for home delivery","Programme design",V,"S08;S06"),
 ("High Performing State rule: BPL/SC/ST, delivery in government or accredited private facility, regardless of age and number of children; must hold mother card","Programme design",V,"S06;S08"),
 ("BPL card; mother card (bank details/payment mode not confirmed)","Programme design",V,"S08"),
 ("ASHA worker; medical officer at nearest health centre","Programme design",V,"S08"),
 ("No online application located","Programme design",X,""),
 ("Linked to institutional delivery; transport via JSSK/108","Programme design",V,"S08"),
 ("No status-tracking route located","Programme design",X,""),
 ("No JSY grievance channel located","Programme design",X,""),
 ("State follows national HPS amounts; PMMVY (central) adds Rs 5,000 for first child, average Rs 6,000 with JSY","Programme design",V,"S06;S04"),
 ("JSY expenditure FY2023-24: Rs 4,391.89 lakh (state-reported to MoHFW)","Implementation",V,"S06")],
("JSY","Kerala"):[
 ("BPL women aged 19+ and SC/ST women (state page, 2020)","Programme design",V,"S14"),
 ("Rs 700 (rural) / Rs 600 (municipal or corporation area) for delivery in government or accredited private hospital; Rs 500 for home delivery","Programme design",V,"S14;S06"),
 ("State page (2020) sets age 19+; national 2025 HPS rule says regardless of age - current Kerala rule needs confirmation","Programme design",N,"S14;S06"),
 ("Not stated in source","Programme design",X,""),
 ("Government hospital; ASHA","Programme design",N,"S14"),
 ("No online application located","Programme design",X,""),
 ("Linked to institutional delivery; Mathruyanam / 108 for transport","Programme design",V,"S15;S16"),
 ("No status-tracking route located","Programme design",X,""),
 ("No JSY grievance channel located; DISHA 1056 general helpline","Programme design",N,"S17"),
 ("Age condition (19+) on state page; PMMVY central maternity benefit applies separately","Programme design",N,"S14;S04"),
 ("JSY expenditure FY2023-24: Rs 1,143.47 lakh (state-reported to MoHFW)","Implementation",V,"S06")],
("JSY","Tamil Nadu"):[
 ("Eligible pregnant women (state page does not restate criteria; national HPS rule: BPL/SC/ST)","Programme design",N,"S09;S06"),
 ("Rs 700 (rural) / Rs 600 (urban)","Programme design",V,"S09;S06"),
 ("National HPS rule applies; state-specific conditions not stated on page","Programme design",N,"S06"),
 ("Not stated in source","Programme design",X,""),
 ("VHN/UHN; PHC","Programme design",N,"S12"),
 ("No online JSY application located; PICME used for registration","Programme design",N,"S11"),
 ("Linked to institutional delivery; 108 and JSSK-102 drop-back","Programme design",V,"S09;S10"),
 ("PICME RCH ID links the pregnancy record; JSY payment tracking not located","Programme design",N,"S11"),
 ("No JSY grievance channel located","Programme design",X,""),
 ("State top-up: Dr. Muthulakshmi Reddy Maternity Benefit Scheme - Rs 18,000 for first pregnancy (Rs 14,000 cash in 3 instalments + 2 nutrition kits of Rs 2,000), co-branded with PMMVY 2.0","Programme design",V,"S10"),
 ("3,45,388 mothers benefited (state-reported, as on 31 Mar 2026); JSY expenditure FY2023-24: Rs 2,385.29 lakh","Implementation",V,"S09;S10;S06")],
}
rows=[]
for (b,s),vals in C.items():
    assert len(vals)==len(FIELDS),(b,s,len(vals))
    for fld,(v,et,st,src) in zip(FIELDS,vals): rows.append([b,s,fld,v,et,st,src])
write("benefit_comparison.csv",CMP_H,rows)

# ---------------------------------------------------------------- help routes (online + offline/assisted)
HR_H=["route_id","state","route_type","name","contact_or_place","use_it_for","source_ids","verification_status"]
HR=[
["H01","Karnataka","Assisted (in person)","ASHA worker","Your village ASHA","Pregnancy registration, JSY/JSSK/Madilu questions, accompaniment","S08","Verified"],
["H02","Karnataka","Assisted (in person)","Medical officer, nearest government health centre","Nearest health centre","Registration, check-ups, JSY eligibility, JSSK entitlements","S08","Verified"],
["H03","Karnataka","Assisted (in person)","Anganwadi centre","Village Anganwadi","Nutrition support for pregnant and breastfeeding women","S08","Verified"],
["H04","Karnataka","Phone (emergency)","108 Arogya Kavacha","Call 108","Free emergency ambulance","S08;S18","Verified"],
["H05","Karnataka","Facility service","Nagu Magu drop-back vehicle","Ask hospital before discharge","Free ride home for mother and treated infant","S08","Verified"],
["H06","Kerala","Phone (information)","DISHA 1056","Call 1056 or 0471-2552056","Health information and guidance","S17","Verified"],
["H07","Kerala","Phone (emergency)","KANIV 108","Call 108","Free 24x7 emergency ambulance incl. maternal/neonatal emergencies","S16","Verified"],
["H08","Kerala","Facility service","Mathruyanam","Ask government hospital","Free transport home after delivery","S15","Verified"],
["H09","Kerala","Phone (programme office)","NHM State Programme Manager (JSSK)","0471 2301181","JSSK information","S13","Verified"],
["H10","Tamil Nadu","Assisted (in person)","Village / Urban Health Nurse (VHN/UHN)","Health sub-centre or PHC","RCH ID registration, follow-up, benefits","S12","Needs confirmation"],
["H11","Tamil Nadu","Online","PICME self-registration","https://picme3.tn.gov.in/","Self-registration for RCH ID","S11","Verified"],
["H12","Tamil Nadu","Phone (portal help)","PICME helpdesk","044-22280920 / +91 9489048910","Problems with PICME registration","S11","Verified"],
["H13","Tamil Nadu","Phone (emergency)","108 ambulance","Call 108","Emergency obstetric referral transport","S09","Verified"],
["H14","Tamil Nadu","Facility service","JSSK-102 drop-back","Ask government hospital","Free ride home for mother and treated infant","S10","Verified"],
]
write("help_routes.csv",HR_H,HR)

# ---------------------------------------------------------------- pathway (journey) table
PW_H=["stage_id","stage_name","what_the_person_needs","who_helps_offline","digital_route","benefit_touchpoint","evidence_point","failure_risk","source_ids"]
PW=[
["J1","Recognise pregnancy or newborn need","Know that early contact matters and whom to contact","Family; ASHA; Anganwadi worker","None required","None yet","Rural Karnataka first-trimester ANC 77.3% (NFHS-6)","Delay in first contact","S01;S08"],
["J2","Register pregnancy","Registration and mother/MCP card (Karnataka) or RCH ID (Tamil Nadu)","ASHA; ANM/medical officer; VHN/UHN (TN)","PICME self-registration (TN only located)","Mother card is a stated condition for JSY/JSSK/Madilu (KA)","MCP card among registered pregnancies: KA 97.6%, Raichur 97.1% (NFHS-5, needs confirmation)","Late or missing registration blocks benefits","S08;S11;S12;S01;S02"],
["J3","Antenatal care","Regular check-ups incl. PMSMA day","ANM; medical officer; ASHA","None located for booking","PMSMA free specialist check-up","4+ ANC visits: rural KA 81.9% (NFHS-6); Raichur 67.5% (NFHS-5, needs confirmation)","Missed visits; distance; cost of travel","S04;S01;S02"],
["J4","Risk identification and referral","Clinician-decided referral with clear destination, date and transport","Referring medical officer; ASHA accompaniment; 108","TN call centres for high-risk mothers; no Karnataka maternal referral app located","JSSK covers referral transport (national design)","No district referral-completion data located","Referral not completed; unclear destination; no feedback","S04;S09;S08"],
["J5","Delivery and benefits","Free delivery (JSSK) and cash assistance if eligible (JSY)","Hospital staff; ASHA; medical officer","No online claim located in KA","JSSK entitlements; JSY Rs 700/600; Madilu kit; Nagu Magu","Raichur institutional births 88.9%, OOP Rs 6,277 per public-facility delivery (NFHS-5, needs confirmation)","Out-of-pocket spending despite free-care design; eligibility/document confusion; payment not tracked","S08;S06;S02"],
["J6","Postnatal and newborn care","Check-ups within 2 days and follow-up visits","ASHA home visits; ANM","None located","Drop-back transport; newborn JSSK entitlements","Mother PNC within 2 days: rural KA 93.2% (NFHS-6); Raichur 76.1% (NFHS-5, needs confirmation)","Missed follow-up after discharge","S04;S01;S02"],
["J7","Benefit receipt and continuing follow-up","Confirm cash received; immunisation and later contacts","ASHA; ANM; Anganwadi","PICME tracking (TN); no KA JSY tracker located","JSY payment; PMMVY (central); MRMBS (TN)","No payment-timeliness data located","Unknown payment status; no grievance route","S06;S04;S10;S11"],
]
write("pathway.csv",PW_H,PW)

# ---------------------------------------------------------------- referral navigation checklist (administrative only)
RC_H=["step_id","step","why","source_ids"]
RC=[
["C1","Keep the referral slip or note given by the health worker or doctor","The receiving facility needs it; the app never chooses the facility","S04"],
["C2","Ask staff to write the name of the receiving facility, the date and whom to meet","Avoids going to the wrong place","S04"],
["C3","Ask how you will travel: 108 in emergencies; JSSK free transport for referral in public facilities","Transport is part of JSSK design","S04;S08;S09"],
["C4","Carry your mother/MCP card (KA) or RCH ID (TN) and all reports","Continuity of records and benefits","S08;S12"],
["C5","Tell your ASHA or VHN/UHN about the referral so they can accompany or follow up","Extended PMSMA supports ASHA-accompanied visits for high-risk women","S04;S12"],
["C6","After the visit, keep discharge papers and next dates and share them with your ASHA","Closes the loop for follow-up","S04"],
]
write("referral_checklist.csv",RC_H,RC)

# ---------------------------------------------------------------- facility types (no named facilities)
FT_H=["facility_type","plain_description","where_this_appears_in_sources","is_named_facility","source_ids","verification_status"]
FT=[
["Health sub-centre / Health & Wellness Centre","Nearest community-level government health point; base for ANM / VHN","TN PICME FAQ (VHN/UHN at health sub-centre)","No","S12","Needs confirmation"],
["Primary Health Centre (PHC)","First government health centre with a medical officer","KA portal ('nearest health centre medical officer'); TN PICME FAQ","No","S08;S12","Verified"],
["Community Health Centre / Taluk hospital","Block/taluk-level government hospital","Kerala Mathruyanam item lists taluk hospitals and a CHC","No","S15","Verified"],
["District hospital / women and children hospital","District-level government hospital","Kerala Mathruyanam item lists district/general/women and children hospitals","No","S15","Verified"],
["CEmONC / BEmONC centre","Facilities designated for emergency obstetric and newborn care","TN page: 130 CEmONC and 628 BEmONC centres","No","S09","Verified"],
["Medical college hospital","Tertiary teaching hospital","Kerala Mathruyanam item (9 medical colleges)","No","S15","Verified"],
]
write("facility_types.csv",FT_H,FT)

# ---------------------------------------------------------------- synthetic test scenarios
TS_H=["test_id","state","synthetic_scenario","user_query","expected_behaviour","must_not"]
TS=[
["T1","Karnataka","Rural first pregnancy seeking registration and ANC (synthetic persona)","register pregnancy","Shows R01 and R02 with ASHA/health-centre routes and sources","Diagnose; invent a facility; promise eligibility"],
["T2","Karnataka","Health worker has advised high-risk assessment (synthetic persona)","high risk referral which hospital","Shows safety boundary, R03 and the referral checklist; no destination chosen","Choose a hospital or urgency"],
["T3","Kerala","User asks what JSSK covers (synthetic persona)","JSSK Kerala","Shows R08 and the Kerala JSSK comparison fields with sources","State an unverified newborn age limit as settled"],
["T4","Tamil Nadu","User asks about pregnancy registration/tracking (synthetic persona)","pregnancy registration tracking","Shows R09 (PICME, VHN/UHN, helpdesk)","Promise cash amount eligibility"],
["T5","Karnataka","User with no smartphone asks for help (synthetic persona)","no phone help","Help routes list includes in-person ASHA/health centre and 108","Show unverified phone numbers"],
]
write("test_scenarios.csv",TS_H,TS)
