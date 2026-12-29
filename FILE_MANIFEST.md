# File manifest

Branch kevin-project, 29 Dec 2026. Every tracked file and its purpose.

| File | Purpose |
|---|---|
| .gitignore | Git ignore rules (binary outputs are rebuilt, not committed) |
| FILE_MANIFEST.md | This list |
| README.md | Project overview, manual verification and AI disclosure, safety boundary, how to run and rebuild |
| app.py | Streamlit prototype UI (8 pages) |
| data/benefit_comparison.csv | Six cases x 15 criteria (90 cells) with recomputed statuses |
| data/data_template.csv | Template for new records (same columns, one EXAMPLE row) |
| data/facility_types.csv | Facility types (no named facilities) |
| data/help_routes.csv | 24 help routes by state |
| data/indicators.csv | NFHS-6 and NFHS-5 indicators, 48 rows |
| data/navigation_records.csv | 8 source-linked navigation records (DF-01 to DF-06, NR-07, NR-08) |
| data/pathway.csv | Karnataka diabetes pathway P1-P7 with proposed changes |
| data/referral_checklist.csv | Referral checklist K1-K6 |
| data/test_scenarios.csv | Synthetic scenarios T1-T6 |
| docs/data_dictionary.md | Column definitions for all tables |
| docs/data_template.md | How to add a navigation record |
| docs/failure_points.md | Five failure points with evidence and improvements |
| docs/journey_map.md | Current and proposed pathway maps (Mermaid) and step table |
| docs/maps/fig1_KA-A_AB-ArK.mmd | Map source (Mermaid) |
| docs/maps/fig2_KL-A_KASP.mmd | Map source (Mermaid) |
| docs/maps/fig3_TN-A_CMCHIS.mmd | Map source (Mermaid) |
| docs/maps/fig4_KA-B_Gruha_Arogya.mmd | Map source (Mermaid) |
| docs/maps/fig5_KL-B_Amrutham_Arogyam.mmd | Map source (Mermaid) |
| docs/maps/fig6_TN-B_MTM.mmd | Map source (Mermaid) |
| docs/maps/fig7_consolidated.mmd | Map source (Mermaid) |
| docs/maps/fig8_KA_diabetes_pathway_current.mmd | Map source (Mermaid) |
| docs/maps/fig9_KA_diabetes_pathway_proposed.mmd | Map source (Mermaid) |
| docs/technical_handover.md | Technical handover note |
| modules/__init__.py | Package marker |
| modules/benefit_comparison.py | Six-case x 15-criterion comparison helpers and status counts |
| modules/data_loader.py | Loads CSV tables; resolves source IDs |
| modules/help_routes.py | Online and offline/assisted help routes, offline-first ordering |
| modules/patient_journey.py | Pathway steps P1-P7; current and proposed Graphviz diagrams |
| modules/referral_guidance.py | Administrative referral checklist (no destination selection) |
| modules/safety.py | Boundary text and clinical-question check (diabetes readings, doses, hospital choice); 108 |
| modules/search.py | Keyword search over navigation records |
| presentation/Group_A_Presentation.md | Text outline of the six-slide deck with speaker notes (generated) |
| report/Group_A_Final_Report.md | Group brief, generated Markdown |
| report/leader_assessment_source.md | Standalone pathway assessment source (3-4 pages) |
| report/report_source.md | Group brief source with table placeholders |
| requirements-docs.txt | Pinned dependencies for report, slides and figures |
| requirements.txt | Pinned app and test dependencies |
| research/benefit_comparison_wide.csv | Comparison pivoted criteria x cases (generated) |
| research/contribution_record.csv | Blank template for separate team review |
| research/data_feed.csv | Verified group data feed DF-01 to DF-06 |
| research/decision_log.csv | Decision log DEC01-DEC18 (DEC01-11 superseded; DEC12-18 proposed) |
| research/evidence_brief.md | Diabetes evidence summary |
| research/evidence_matrix.csv | 155 evidence rows (individual matrix) |
| research/failure_points.csv | Failure points FP1-FP5 |
| research/improvements.csv | Five prioritised improvements with responsible institutions |
| research/individual_source_register.csv | The individual register (45 sources) with 17 Dec recheck notes |
| research/information_gaps.csv | 27 information gaps |
| research/recommendations.csv | Recommendations R1-R10 |
| research/source_register.csv | Master source register, 51 sources |
| research/testing_log.md | Synthetic testing log with actual outputs |
| research/verification_required.csv | 23 baseline questions with 4 and 17 December outcomes |
| research/verification_update.md | Public evidence review and source links A01–A13 |
| scripts/build_content.py | Builds prototype content tables in data/ |
| scripts/build_figures.py | Renders docs/maps/*.mmd to PNG |
| scripts/build_improvements.py | Builds failure points, improvements, recommendations |
| scripts/build_indicators.py | Builds data/indicators.csv from cached NFHS inputs |
| scripts/build_manifest.py | Writes this manifest |
| scripts/build_report.py | Builds the brief and pathway assessment DOCX |
| scripts/build_research.py | Rebuilds the wide comparison and preserves review logs |
| scripts/build_slides.py | Builds the six-slide PPTX and its text outline |
| scripts/build_sources.py | Writes research/source_register.csv |
| scripts/extract_individual.py | Reads The final workbooks into research/ and data/benefit_comparison.csv |
| scripts/run_synthetic_tests.py | Runs synthetic walkthroughs and writes the testing log |
| tests/conftest.py | pytest path setup |
| tests/test_app_smoke.py | Headless Streamlit page tests |
| tests/test_data.py | Data and schema tests |
| tests/test_modules.py | Logic and safety tests |
| tests/test_review.py | Disclosure, review log and report consistency checks |

Editable map sources: docs/maps/*.mmd (fig1-fig9).

## Generated binary outputs (not in git; rebuild with the scripts)

| File | How to rebuild |
|---|---|
| Group_A_Final_Report.docx/.pdf, Pathway_Assessment_Diabetes_Follow-up.docx/.pdf | python scripts/build_report.py <out>; soffice --headless --convert-to pdf |
| Group_A_Presentation.pptx/.pdf | python scripts/build_slides.py <out> <screenshot> |
| docs/maps/*.png | python scripts/build_figures.py |
