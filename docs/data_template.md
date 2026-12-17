# Data template for new navigation records

File: `data/data_template.csv`. It has the same 19 columns as `data/navigation_records.csv` and one row marked EXAMPLE, which must be deleted before use.

## Rules
1. **One record = one benefit step a citizen can act on** (for example "free medicines at the AAM"), not a whole scheme.
2. **Every factual field needs a source.** Put the source IDs in `source_ids` (separated by `;`). Each ID must already exist in `research/source_register.csv`; add the source there first, with its URL, access date and status.
3. **Write in plain language**, at the level of a short leaflet. No clinical advice: never readings, targets, medicines, doses or which hospital to choose.
4. **Say what is not known.** Anything not confirmed goes in `fields_to_be_confirmed`, not in the summary.
5. `verification_status`: Verified (official), Verified (secondary), Partly verified or Needs confirmation. `date_verified` uses YYYY-MM-DD and is the date the source was last opened.
6. `offline_assisted_route` comes before `online_route`: the app lists help offline-first.
7. Append the row to `navigation_records.csv` (or to the list in `scripts/build_content.py`), then run `python -m pytest -q`. The tests check the columns, source IDs, statuses, dates and the 6-10 record range.

## Columns
| Column | What to write |
|---|---|
| record_id | DF-xx (from the group data feed) or NR-xx (new) |
| title | Short plain title |
| state | Karnataka, Kerala or Tamil Nadu |
| benefit / benefit_type | Scheme name / Hospitalisation assurance or Community NCD programme |
| journey_stage | P1-P7 from `data/pathway.csv` |
| plain_language_summary | 2-3 sentences |
| who_is_eligible, documents_needed, how_to_apply | As the source states them |
| offline_assisted_route, online_route, grievance_route | Where to go, who helps, what exists online (or "None found") |
| what_you_can_do | One practical next step |
| fields_to_be_confirmed | Open questions |
| source_ids, official_url | Source IDs; main official URL |
| verification_status, date_verified | See rule 5 |
