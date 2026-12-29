"""Writes research/source_register.csv: ONE merged register for the group package.
S01-S45 come unchanged (IDs kept) from the individual register (research/individual_source_register.csv,
extracted from Kevin_Joseph_Source_Register_Final.xlsx). S46-S51 are group-level additions carried over from the
earlier group register (opened 17 Dec 2026). verification_status uses three levels for the group:
Verified (opened, official) / Needs confirmation (secondary, partly opened or not directly confirmed) / Not located (not opened)."""
import csv, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
H = ["source_id","title","publisher","url","source_type","publication_date","date_accessed","opened","verification_status","reliability_note","used_for","origin"]

def status(opened, stype):
    if opened.startswith("No"): return "Not located"
    if opened.startswith("Partly"): return "Needs confirmation"
    if not stype.lower().startswith("official"): return "Needs confirmation"
    return "Verified"

# The historical register assumed every follow-up was additive.
# Keep the original sheet intact while qualifying that inference for the group.
def group_note(row):
    if row["ID"] == "S41":
        return ("The first five categories (686, 215, 36, 23, 56) total 1,016. "
                "The 113 follow-up entries require clarification before adding them. "
                "Compare the reporting period and package definitions with S40.")
    return row["Reliability note"]

rows = []
for r in csv.DictReader(open(ROOT/"research"/"individual_source_register.csv", encoding="utf-8")):
    rows.append([r["ID"], r["Title"], r["Publisher"], r["URL"], r["Source type"], r["Document date"], r["Access date"],
                 r["Opened successfully (Yes / Partly / No)"], status(r["Opened successfully (Yes / Partly / No)"], r["Source type"]),
                 (group_note(r) + (" | " + r.get("Recheck 17-12-2026","") if r.get("Recheck 17-12-2026") else "")).strip(),
                 r["Cases and criteria supported"], "Individual register (v1.0, rechecked 17-12-2026)"])
ADD = [
 ["S46","National Family Health Survey (NFHS-6) 2023-24: India and State/UT Fact Sheets","International Institute for Population Sciences (IIPS), MoHFW","https://www.nfhsiips.in/nfhsuser/assets/National%20Family%20Health%20Survey%20%28NFHS-6%29%202023-2024%20Fact%20Sheets.pdf","Official (national survey)","2026","2026-12-29","Yes","Verified","Fact sheet indicators 80, 83, 86, 89 (adults 15+, blood sugar and blood pressure) checked for Karnataka, Kerala and Tamil Nadu on PDF pages 73, 77 and 117","Group: burden context (data/indicators.csv)","Group register"],
 ["S47","Health and Family Welfare Department - list of services (Yuva Kanaja portal)","Government of Karnataka","https://yuvakanaja.karnataka.gov.in/54/health-and-family-welfare-department/en","Official (state government portal)","Undated","2026-12-17","Yes","Verified","Lists 108 Arogya Kavacha emergency ambulance service","Group: emergency number 108 (Karnataka) in the safety text","Group register"],
 ["S48","KANIV 108 Ambulance Project brochure","Department of Health and Family Welfare, Government of Kerala","https://health.kerala.gov.in/assets/backend/uploads/Galleryitem/17603606881645280560.pdf","Official (state health department)","2025","2026-12-17","Yes","Verified","108 toll-free, 24x7 emergency ambulance","Group: emergency number 108 (Kerala) in the safety text","Group register"],
 ["S49","Maternal Health - National Health Mission Tamil Nadu","National Health Mission, Tamil Nadu","https://nhm.tn.gov.in/maternal-health/","Official (state NHM)","Undated","2026-12-17","Yes","Verified","Names 108 emergency ambulance service in Tamil Nadu","Group: emergency number 108 (Tamil Nadu) in the safety text","Group register"],
 ["S50","The Online Referral System in the state health insurance scheme of Karnataka (WHO IRIS record)","World Health Organization (IRIS)","https://iris.who.int/items/8d9804dc-a1b4-4fae-a87e-ef005a836823","International organisation (record only)","Undated","2026-12-17","Partly","Needs confirmation","Only the record title and abstract page were read","Group: context for referral within AB-ArK (not used for any rule)","Group register"],
 ["S51","Arogya Sahayavani (104) page","National Health Mission Karnataka","https://nhm.karnataka.gov.in/45/arogya-sahayavani-%28104%29/en","Official (state NHM)","Undated","2026-12-17","No","Not located","Page did not load on 17-12-2026; the 104 number in DF-04 rests on S35 instead","Group: not used for any claim","Group register"],
]
rows += ADD
with open(ROOT/"research"/"source_register.csv","w",newline="",encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(H); w.writerows(rows)
from collections import Counter
print("source_register.csv", len(rows), dict(Counter(r[8] for r in rows)))
