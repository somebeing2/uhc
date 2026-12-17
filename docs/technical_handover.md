# Technical handover note

Prepared 17 December 2026 by the AI assistant (Grok Bot) on Kevin Joseph's behalf; to be reviewed by Kevin Joseph (interim coordinator). Audience: Athul Krishna V K (prototype lead), Sathyanarayana V (team leader, on return) and the supervisor.

## 1. What changed
| Area | Earlier on this branch (commit 07bb203) | Now |
|---|---|---|
| Topic | Maternal and newborn care (JSSK + JSY), Raichur | Diabetes follow-up in Karnataka (Gruha Arogya screening -> AAM follow-up -> AB-ArK hospital care), with Kerala and Tamil Nadu comparators (decision DEC12) |
| Records | 10 maternal records | 8 records: DF-01 to DF-06 from Kevin's verified group data feed, NR-07 (follow-up after diagnosis, partly verified), NR-08 (referral and return) |
| Comparison | 2 benefits x 3 states x 11 fields | 6 cases x 15 criteria (90 cells) from Kevin's individual matrix, with recomputed cell statuses |
| Sources | 24 sources | 51 (S01-S45 from Kevin's register + S46-S51 for NFHS-6 and helplines) |
| Journey | J1-J7 maternal | P1-P7 diabetes pathway with current and proposed views (`docs/maps/fig8`, `fig9`) |
| Synthetic data | `data/synthetic/` | Removed; the app shows facility types only |
| Tests | 19 | 20 pytest tests + 6 synthetic walkthroughs |

Athul's colour scheme, radio navigation and page structure were kept. The earlier maternal content remains in git history only.

## 2. How data flows
`research/source_register.csv` is the master list. `scripts/extract_individual.py` reads Kevin's final workbooks (matrix, register, data feed) into `research/` and `data/benefit_comparison.csv`. `scripts/build_content.py` writes the app tables in `data/`; `scripts/build_research.py` and `scripts/build_improvements.py` write the decision log, gaps, contribution record, failure points, improvements and recommendations. **Edit the script lists, re-run, then run pytest.** The tests fail if a source ID is missing, a status is invalid, the record count leaves 6-10, a record lacks a source or date, a comparison cell lacks a status, or the template columns drift from the records.

To add a record, follow `docs/data_template.md` and `data/data_template.csv`.

## 3. Safety design
- `modules/safety.py`: boundary text plus a keyword check for clinical questions (readings, doses, insulin, "which hospital", symptoms). Keyword matching is crude and can miss questions; it is not a clinical filter.
- The referral checklist appears only after the user confirms a health worker advised referral; it never names a destination.
- Only contacts found in official sources are shown: 108 in all three states (S47-S49), and the scheme helplines in the data feed. Karnataka 104 is not shown (S51 not located).

## 4. Known limitations and next steps
1. English only; Kannada, Malayalam and Tamil summaries need native-speaker review.
2. NR-07 is partly verified: follow-up rules are not published (S08, S45). Update it if a Gruha Arogya order is found.
3. CMCHIS helpline hours and the G.O. 560 text still need a browser check (research/information_gaps.csv).
4. Binary files (DOCX, PDF, PPTX, PNG) are not in git; rebuild them with the scripts. The GitHub connector used for this session pushes text only.
5. Streamlit 1.52.2 is pinned; `use_container_width` is deprecated in later releases.

## 5. Open questions for the team
- Athul: review the rebuilt pages and your contribution record entry.
- Sathyanarayana (on return): review the pathway assessment and the five improvements, drafted in your absence.
- Supervisor: confirm DEC12-DEC18 in `research/decision_log.csv`, and approve any real-user testing before it happens.
