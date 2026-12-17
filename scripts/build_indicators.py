"""Builds data/indicators.csv: one canonical, de-duplicated indicator table.
Inputs (cached on the box, not committed): NFHS-6 fact sheet text parsed from S01,
and the NFHS-5 district/state CSV transcription (S02)."""
import csv, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
CACHE = pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path("/workspace/uhc-project/sources_cache")
H=["indicator_id","geography","geography_level","area","survey_round","reference_period","indicator_code","indicator_name","value","unit","source_id","verification_status","note"]
NF6={28:("ANC_FIRST_TRI","Mothers who had an antenatal check-up in the first trimester"),
     30:("ANC4","Mothers who had at least 4 antenatal care visits"),
     34:("MCP_CARD","Registered pregnancies for which the mother received an MCP card"),
     35:("INST_BIRTH","Institutional births"),
     36:("INST_BIRTH_PUBLIC","Institutional births in public facility"),
     41:("PNC_MOTHER_2D","Mothers who received postnatal care from a health personnel within 2 days of delivery"),
     43:("PNC_CHILD_2D","Children who received postnatal care from a health personnel within 2 days of delivery"),
     7:("HH_INSURANCE","Households with any usual member covered under a health insurance/financing scheme")}
ST={"Karnataka":"Karnataka","Kerala":"Kerala","TamilNadu":"Tamil Nadu"}
ABB={"Karnataka":"KA","Kerala":"KL","Tamil Nadu":"TN"}
rows=[]
data=json.load(open(CACHE/"nfhs6_parsed.json"))
for key,state in ST.items():
    for n,(code,name) in NF6.items():
        label,vals=data[key][str(n)]
        urban,rural,total,nf5=vals
        for area,v,rnd,per in [("Total",total,"NFHS-6","2023-24"),("Rural",rural,"NFHS-6","2023-24"),("Total",nf5,"NFHS-5","2019-21")]:
            note="NFHS-5 value as printed in the NFHS-6 fact sheet comparison column" if rnd=="NFHS-5" else "Last birth / births in 5 years before survey as defined in fact sheet"
            rows.append([f"{ABB[state]}_{rnd.replace('-','')}_{area[0]}_{code}",state,"State",area,rnd,per,code,name,v,"percent","S01","Verified",note])
# Raichur district NFHS-5 (secondary transcription, needs confirmation)
RC={"12.":("HH_INSURANCE","percent"),"32.":("ANC_FIRST_TRI","percent"),"33.":("ANC4","percent"),"37.":("MCP_CARD","percent"),
    "38.":("PNC_MOTHER_2D","percent"),"39.":("OOP_DELIVERY_PUBLIC","rupees"),"41.":("PNC_CHILD_2D","percent"),"42.":("INST_BIRTH","percent"),"43.":("INST_BIRTH_PUBLIC","percent")}
NAMES={c:n for c,n in NF6.values()}; NAMES["OOP_DELIVERY_PUBLIC"]="Average out-of-pocket expenditure per delivery in a public health facility"
with open(CACHE/"NFHS-5-Districts.csv",encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["State"]=="Karnataka" and r["District"]=="Raichur":
            k=r["Indicator"].split(" ")[0]
            if k in RC:
                code,unit=RC[k]
                rows.append([f"RCR_NFHS5_T_{code}","Raichur (Karnataka)","District","Total","NFHS-5","2019-20",code,NAMES[code],r["NFHS-5"],unit,"S02","Needs confirmation","District value from secondary transcription; confirm against IIPS Raichur fact sheet"])
with open(CACHE/"NFHS-5-States.csv",encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["state"]=="Karnataka" and "out-of-pocket" in r["indicator"]:
            rows.append(["KA_NFHS5_T_OOP_DELIVERY_PUBLIC","Karnataka","State","Total","NFHS-5","2019-20","OOP_DELIVERY_PUBLIC",NAMES["OOP_DELIVERY_PUBLIC"],r["nfhs5_total"],"rupees","S02","Needs confirmation","State value from secondary transcription; NFHS-6 equivalent not extracted"])
ids=[r[0] for r in rows]; assert len(ids)==len(set(ids)), "duplicate ids"
with open(ROOT/"data"/"indicators.csv","w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(H); w.writerows(rows)
print(len(rows),"indicator rows")
