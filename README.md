# Group A - Inclusive UHC and Digital Access: diabetes follow-up navigator (Karnataka)

UNDP South Region Internship, Group A. Branch `kevin-project`, 17 December 2026.

**Question.** How does a person in Karnataka move from screening for diabetes to care, benefits, referral and follow-up, including when digital access is difficult? Comparators: Kerala and Tamil Nadu.

**What this repository holds**
- A Streamlit prototype (`app.py` + `modules/`) that turns verified public information into plain-language navigation: find help, current and proposed journey, referral checklist, six-case benefit comparison, offline-first help routes, NFHS-6 indicators, and sources.
- The research tables behind the group brief (`research/`), the content tables the app reads (`data/`), the brief and pathway assessment sources (`report/`), editable workflow maps (`docs/maps/*.mmd`), and the build scripts (`scripts/`).

**Who did what (honest attribution).** Athul Krishna V K built the starter app and UI style. Kevin Joseph (member; interim project coordinator while the assigned leader, Sathyanarayana V, was unavailable) did the individual six-case comparison with AI assistance and directed this package. The restructuring, the code, the content tables, the brief drafts and the test runs in this branch were produced by an AI assistant (Grok Bot) on Kevin Joseph's behalf; Kevin Joseph is reviewing them. Athul and Sathyanarayana have not yet reviewed their entries in `research/contribution_record.csv`.

## Safety boundary
The prototype is a navigation aid, not a medical tool. It never diagnoses, interprets sugar or BP readings, suggests medicines or doses, or chooses a hospital. Clinical questions get a boundary message pointing to the ASHA, CHO or doctor; emergencies point to 108. It has **not been tested with real users**; all testing is synthetic (`research/testing_log.md`).

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
python -m pytest -q                       # 20 tests
python scripts/run_synthetic_tests.py     # rewrites research/testing_log.md
```

## Rebuild the data and documents
```bash
python scripts/extract_individual.py <individual-workbooks-folder>   # evidence matrix, comparison, data feed
python scripts/build_sources.py && python scripts/build_indicators.py <cache>
python scripts/build_content.py && python scripts/build_research.py && python scripts/build_improvements.py
pip install -r requirements-docs.txt
python scripts/build_figures.py           # renders docs/maps/*.mmd to PNG (needs mermaid-cli)
python scripts/build_report.py <out-dir>  # group brief + pathway assessment DOCX
python scripts/build_slides.py <out-dir> <screenshot.png>
python scripts/build_manifest.py
```
PDFs: `soffice --headless --convert-to pdf <file>`.

## Status of the evidence (17 December 2026)
- Six-case matrix: 90 cells - 62 Verified (official), 16 Verified (secondary), 4 Unverified, 3 Not found, 5 Conflict; 155 evidence rows.
- Merged source register: 51 sources - 42 Verified, 6 Needs confirmation, 3 Not located.
- Navigation records: 8 (DF-01 to DF-06 from the verified group data feed, plus NR-07 and NR-08).

See `FILE_MANIFEST.md` for every file and `docs/technical_handover.md` for maintenance.
