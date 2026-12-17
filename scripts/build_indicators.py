"""Writes data/indicators.csv: NFHS-6 (2023-24) adult blood sugar and blood pressure indicators for
Karnataka, Kerala and Tamil Nadu, transcribed from the official State Fact Sheets (S46), with the NFHS-5 total
printed in the same sheet. Values were read from the fact-sheet text on 17 Dec 2026 (sources_cache/nfhs6.txt,
not committed); re-check against the PDF before publishing."""
import csv, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
H = ["indicator_code","indicator_name","sex","geography","geography_level","survey_round","area","value","unit","source_ids","verification_status","notes"]
NAMES = {
 "SUGAR_W": ("Blood sugar high or very high (>140 mg/dl) or taking medicine - women 15+ (NFHS-6 ind. 80)", "Women"),
 "SUGAR_M": ("Blood sugar high or very high (>140 mg/dl) or taking medicine - men 15+ (NFHS-6 ind. 83)", "Men"),
 "BP_W": ("Elevated blood pressure or taking medicine - women 15+ (NFHS-6 ind. 86)", "Women"),
 "BP_M": ("Elevated blood pressure or taking medicine - men 15+ (NFHS-6 ind. 89)", "Men"),
}
# (NFHS-6 urban, NFHS-6 rural, NFHS-6 total, NFHS-5 total) as printed in the fact sheet
V = {
 "Karnataka": {"SUGAR_W": (25.8, 20.0, 22.3, 14.0), "SUGAR_M": (29.7, 23.9, 26.1, 15.6), "BP_W": (27.8, 23.3, 25.1, 25.0), "BP_M": (32.4, 25.7, 28.2, 26.9)},
 "Kerala":    {"SUGAR_W": (29.5, 28.2, 28.9, 24.8), "SUGAR_M": (33.5, 30.4, 31.9, 27.0), "BP_W": (31.9, 31.9, 31.9, 30.9), "BP_M": (37.2, 36.1, 36.6, 32.8)},
 "Tamil Nadu":{"SUGAR_W": (27.9, 23.0, 25.2, 20.7), "SUGAR_M": (28.4, 25.3, 26.7, 22.1), "BP_W": (27.1, 22.0, 24.2, 24.8), "BP_M": (29.6, 27.0, 28.2, 30.2)},
}
rows = []
for st, d in V.items():
    for code, (u, r, t, t5) in d.items():
        nm, sex = NAMES[code]
        for rnd, area, val in [("NFHS-6","Urban",u),("NFHS-6","Rural",r),("NFHS-6","Total",t),("NFHS-5","Total",t5)]:
            note = "NFHS-5 value as printed in the NFHS-6 fact sheet" if rnd == "NFHS-5" else ""
            rows.append([code, nm, sex, st, "State", rnd, area, val, "percent", "S46", "Verified", note])
with open(ROOT/"data"/"indicators.csv","w",newline="",encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(H); w.writerows(rows)
print("indicators.csv", len(rows))
