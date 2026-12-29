# Diabetes follow-up in Karnataka

**Group A · Inclusive UHC and Digital Access · South Region Internship · 29 December 2026**

How can someone who has been screened for diabetes find out where to go next, what to bring and whom to ask for help, even without a smartphone?

The [consolidated brief](report/Group_A_Final_Report.md) follows a person from a home visit to primary care, referral and the return home after hospital treatment. The [journey maps](docs/journey_map.md) show the current pathway and five proposed changes. The [six-slide presentation](presentation/Group_A_Presentation.md) includes speaker notes.

## What the comparison covers

| State | Hospital cover | Community care |
|---|---|---|
| Karnataka | AB-ArK | Gruha Arogya |
| Kerala | KASP | Amrutham Arogyam |
| Tamil Nadu | CMCHIS | Makkalai Thedi Maruthuvam |

The [comparison](data/benefit_comparison.csv) uses the same 15 criteria for each of the six cases. The 17 December analysis draws on [155 evidence rows](research/evidence_matrix.csv). The [source register](research/source_register.csv) contains 45 comparison sources and six additional sources for the group project.

## What we could verify

Public information describes household screening and hospital benefits in Karnataka. The reviewed materials leave practical questions about the next appointment, medicine refills and handover after discharge. The [29 December review](research/verification_update.md) distinguishes public instructions from functions that require sign-in. Read it alongside the original comparison and the [27-item review log](research/information_gaps.csv).

The Streamlit prototype offers eight source-linked records, in-person and phone options, and a referral checklist. Try **Find help** with “free diabetes medicines” in Karnataka. Use fictional queries only. The prototype provides service information. It cannot diagnose, interpret readings, recommend doses or select a hospital.

We tested the prototype with automated checks and [synthetic scenarios](research/testing_log.md). No patients or health workers participated. We did not sign into government portals, submit forms or verify individual eligibility.

## AI assistance and manual verification

We used ChatGPT to cross-check the report, source references, data tables and prototype test results. The work was also checked manually. AI tools assisted with drafting, coding and testing. The team takes responsibility for the final content and conclusions.

## Run the prototype

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Run the checks from the repository root in a second terminal.

```bash
python -m pytest -q
python scripts/run_synthetic_tests.py
```

## Rebuild the documents

The checked-in tables are sufficient to run the app and generate the documents. For the illustrated versions, install Mermaid CLI and ensure the `mmdc` command is available.

```bash
python -m pip install -r requirements-docs.txt
python scripts/build_figures.py
python scripts/build_report.py output
python scripts/build_slides.py output
```

See the [technical handover](docs/technical_handover.md), [data dictionary](docs/data_dictionary.md) and [file manifest](FILE_MANIFEST.md) for maintenance details.
