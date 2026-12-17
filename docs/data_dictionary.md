# Data dictionary

All tables are UTF-8 CSV. source_ids always holds IDs from research/source_register.csv, separated by ';'.

## data/navigation_records.csv

Prototype navigation records (8)

| Column | Notes |
|---|---|
| record_id | DF-xx from the verified group data feed, NR-xx added for the pathway |
| title |  |
| state |  |
| benefit |  |
| benefit_type |  |
| journey_stage | Pathway step P1-P7 |
| plain_language_summary |  |
| who_is_eligible |  |
| documents_needed |  |
| how_to_apply |  |
| offline_assisted_route |  |
| online_route |  |
| grievance_route |  |
| what_you_can_do |  |
| fields_to_be_confirmed | Open questions, kept out of the summary |
| source_ids |  |
| official_url |  |
| verification_status | Verified (official) / Verified (secondary) / Partly verified / Needs confirmation |
| date_verified | Date the source was last opened (YYYY-MM-DD) |

## data/data_template.csv

Empty template with one EXAMPLE row; same columns as navigation_records

| Column | Notes |
|---|---|
| record_id |  |
| title |  |
| state |  |
| benefit |  |
| benefit_type |  |
| journey_stage |  |
| plain_language_summary |  |
| who_is_eligible |  |
| documents_needed |  |
| how_to_apply |  |
| offline_assisted_route |  |
| online_route |  |
| grievance_route |  |
| what_you_can_do |  |
| fields_to_be_confirmed |  |
| source_ids |  |
| official_url |  |
| verification_status |  |
| date_verified |  |

## data/benefit_comparison.csv

Six cases x 15 criteria (90 cells), long format

| Column | Notes |
|---|---|
| case_id | KA-A, KL-A, TN-A (hospitalisation); KA-B, KL-B, TN-B (community NCD) |
| state |  |
| benefit_type |  |
| scheme |  |
| criterion_id |  |
| criterion |  |
| finding |  |
| cell_status | Recomputed from evidence rows: Conflict > Unverified > Not found (only if nothing verified) > Verified (secondary) > Verified (official) |
| evidence_rows | Row numbers in research/evidence_matrix.csv |
| source_ids |  |

## data/help_routes.csv

Online and offline/assisted help routes by state (24)

| Column | Notes |
|---|---|
| route_id |  |
| state |  |
| record_id |  |
| route_type |  |
| name |  |
| details |  |
| online | Yes/No; the app lists offline routes first |
| source_ids |  |
| verification_status |  |

## data/pathway.csv

Karnataka diabetes pathway steps P1-P7

| Column | Notes |
|---|---|
| stage_id |  |
| stage_name |  |
| what_happens |  |
| who_helps_offline |  |
| citizen_digital_access |  |
| staff_digital_access |  |
| benefit_touchpoint |  |
| gap_or_failure_point |  |
| proposed_change | Improvement IDs I1-I5 from research/improvements.csv |
| evidence_status |  |
| source_ids |  |

## data/referral_checklist.csv

Administrative referral checklist K1-K6 (no destination selection)

| Column | Notes |
|---|---|
| step |  |
| what_to_do |  |
| why |  |
| source_ids |  |
| verification_status |  |

## data/facility_types.csv

Facility types in the pathway (no named facilities)

| Column | Notes |
|---|---|
| facility_type |  |
| role_in_pathway |  |
| source_ids |  |
| verification_status |  |
| note |  |

## data/indicators.csv

NFHS-6 (2023-24) and NFHS-5 indicators for the three states (48 rows)

| Column | Notes |
|---|---|
| indicator_code |  |
| indicator_name |  |
| sex |  |
| geography |  |
| geography_level |  |
| survey_round | NFHS-5 or NFHS-6 |
| area | Total / Urban / Rural |
| value |  |
| unit |  |
| source_ids |  |
| verification_status |  |
| notes |  |

## data/test_scenarios.csv

Synthetic walkthroughs T1-T6

| Column | Notes |
|---|---|
| test_id |  |
| synthetic_scenario |  |
| state |  |
| user_query |  |
| expected_behaviour |  |
| must_not | Behaviour that fails the test (for example giving a dose) |

## research/ tables

| File | Content | Columns |
|---|---|---|
| research/source_register.csv | Master register of 51 sources; verification_status Verified / Needs confirmation / Not located; origin = Kevin's register or added | source_id, title, publisher, url, source_type, publication_date, date_accessed, opened, verification_status, reliability_note, used_for, origin |
| research/evidence_matrix.csv | 155 evidence rows from Kevin's final matrix | #, Case ID, State, Scheme, Criterion, Criterion name, Value, Source ID, Source date, Status, Comment / what would resolve |
| research/verification_required.csv | 23 open verification items with outcomes of 4 and 17 December 2026 | #, Case ID, Criterion, Item as recorded, Status, Source ID, What would resolve it, Outcome (4 December 2026), Priority, Target date, Outcome (17 December 2026) |
| research/individual_source_register.csv | Kevin's 45-source register as submitted | ID, Title, Publisher, URL, Document date, Access date, Source type, Opened successfully (Yes / Partly / No), Reliability note, Cases and criteria supported, Recheck 17-12-2026 |
| research/data_feed.csv | Kevin's verified group data feed DF-01 to DF-06 | Record ID, Benefit, State, Who is eligible, Documents needed, How to apply, Where to get help, Grievance route, Official source URL, Date verified, Status, Fields to be confirmed (not included above) |
| research/decision_log.csv | DEC01-DEC11 (maternal scope, superseded) and DEC12-DEC18 (proposed, Kevin to confirm) | decision_id, date, decision, options_considered, rationale, evidence_ids, made_by, status, needs_supervisor_confirmation |
| research/information_gaps.csv | 27 open gaps with what would resolve them | gap_id, case_or_area, description, status, what_would_resolve, owner, priority |
| research/contribution_record.csv | Who did what, including the AI assistant; review status per member | member, assigned_role, task_sheet_assignment, actual_contribution, evidence, dates, review_status, notes |
| research/failure_points.csv | FP1-FP5 on the Karnataka pathway | id, pathway_step, failure_point, evidence, sources, status |
| research/improvements.csv | Five ranked improvements with responsible institutions | rank, id, improvement, addresses, responsible_institution, supporting_actors, link_to_recommendations, expected_effect_hypothesis, why_this_rank |
| research/recommendations.csv | R1-R10 from the individual report | id, recommendation, finding, institution, expected_effect_hypothesis |
| research/benefit_comparison_wide.csv | benefit_comparison pivoted (generated) | benefit_type, criterion_id, criterion, Karnataka - AB-ArK, Kerala - KASP, Tamil Nadu - CMCHIS, Karnataka - Gruha Arogya Yojane, Kerala - Amrutham Arogyam, Tamil Nadu - Makkalai Thedi Maruthuvam (MTM) |
