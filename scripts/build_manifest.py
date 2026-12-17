"""Writes FILE_MANIFEST.md listing every tracked file with its purpose."""
import pathlib, subprocess
ROOT = pathlib.Path(__file__).resolve().parents[1]
P = {
"README.md": "Project overview, setup, safety boundary, layout",
"FILE_MANIFEST.md": "This list",
"app.py": "Streamlit prototype UI (8 pages)",
"requirements.txt": "Pinned app/test dependencies",
"requirements-docs.txt": "Pinned dependencies for report, slides and figures",
"modules/__init__.py": "Package marker",
"modules/data_loader.py": "Loads CSV tables; resolves source IDs",
"modules/safety.py": "Safety text and clinical-question boundary check",
"modules/search.py": "Keyword search over navigation records",
"modules/patient_journey.py": "Journey stages; Mermaid and Graphviz diagrams",
"modules/referral_guidance.py": "Administrative referral checklist (no destination selection)",
"modules/benefit_comparison.py": "JSSK/JSY x 3-state comparison helpers and field check",
"modules/help_routes.py": "Online and offline/assisted help routes, offline-first ordering",
"data/navigation_records.csv": "10 source-linked navigation records (prototype content)",
"data/benefit_comparison.csv": "Two-benefit x three-state comparison, 11 identical fields (long format)",
"data/help_routes.csv": "Verified in-person, phone, facility and online help routes by state",
"data/pathway.csv": "Detailed pathway table J1-J7",
"data/referral_checklist.csv": "Referral navigation checklist C1-C6",
"data/facility_types.csv": "Facility types (no named facilities)",
"data/indicators.csv": "Canonical de-duplicated NFHS indicator table",
"data/test_scenarios.csv": "Synthetic test scenarios T1-T5",
"data/synthetic/facilities_demo_SYNTHETIC.csv": "SYNTHETIC starter demo facilities - not used by app",
"data/synthetic/README.md": "Warning that synthetic data are not real",
"research/source_register.csv": "Master source register (24 sources) with verification status",
"research/evidence_matrix.csv": "Evidence matrix E01-E26 (design vs implementation)",
"research/information_gaps.csv": "Information gaps G01-G13",
"research/decision_log.csv": "Decision log DEC01-DEC11",
"research/contribution_record.csv": "Honest contribution record",
"research/benefit_comparison_wide.csv": "Comparison pivoted fields x states (generated)",
"research/testing_log.md": "Synthetic testing log with actual outputs",
"research/evidence_brief.md": "Starter evidence brief by Athul Krishna V K (kept for record, with note)",
"docs/data_dictionary.md": "Column definitions for all tables",
"docs/journey_map.md": "One-page journey map (Mermaid) and detailed pathway table",
"docs/journey_map.svg": "Journey map figure (vector, generated)",
"docs/failure_points.md": "Five failure points with evidence and improvements",
"docs/technical_handover.md": "Technical handover note",
"report/report_source.md": "Report source with table placeholders",
"report/Group_A_Final_Report.md": "Consolidated report (generated Markdown, ~19 pages as DOCX/PDF)",
"presentation/Group_A_Presentation.md": "Six-slide presentation (Markdown version)",
"scripts/build_sources.py": "Writes research/source_register.csv",
"scripts/build_indicators.py": "Builds data/indicators.csv from cached NFHS inputs",
"scripts/build_content.py": "Builds prototype content tables in data/",
"scripts/build_research.py": "Builds evidence matrix, gaps, decisions, contributions, wide comparison",
"scripts/run_synthetic_tests.py": "Runs synthetic scenarios and writes testing log",
"scripts/build_figures.py": "Draws journey map PNG/SVG",
"scripts/build_report.py": "Builds report Markdown and DOCX",
"scripts/build_slides.py": "Builds six-slide PPTX",
"scripts/build_manifest.py": "Writes this manifest",
"tests/conftest.py": "pytest path setup",
"tests/test_data.py": "Data/schema tests",
"tests/test_modules.py": "Logic and safety tests",
"tests/test_app_smoke.py": "Headless Streamlit page tests",
".gitignore": "Git ignore rules",
}
files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.split()
files = sorted(set(files) | {"FILE_MANIFEST.md"})
lines = ["# File manifest", "", "Branch kevin-project, 17 Dec 2026. Every tracked file and its purpose.", "", "| File | Purpose |", "|---|---|"]
for f in files:
    lines.append(f"| {f} | {P.get(f, 'See README')} |")
lines += ["", "## Generated binary outputs (not in git; regenerate with the scripts)", "", "| File | How to rebuild | Copy on project box |", "|---|---|---|",
          "| report/Group_A_Final_Report.docx | python scripts/build_report.py | /workspace/uhc-project/deliverables/Group_A_Final_Report.docx |",
          "| report/Group_A_Final_Report.pdf | soffice --headless --convert-to pdf (from DOCX), 19 pages | /workspace/uhc-project/deliverables/Group_A_Final_Report.pdf |",
          "| presentation/Group_A_Presentation.pptx | python scripts/build_slides.py | /workspace/uhc-project/deliverables/Group_A_Presentation.pptx |",
          "| docs/journey_map.png | python scripts/build_figures.py | /workspace/uhc-project/deliverables/journey_map.png |"]
(ROOT / "FILE_MANIFEST.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
missing = [f for f in files if f not in P]
print(len(files), "files; without purpose:", missing)
