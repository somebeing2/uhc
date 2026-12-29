# Maintaining the diabetes follow-up navigator

Group A | 29 December 2026

## Run and test

Follow the commands in the [README](../README.md). Use the pinned app requirements and a separate environment for development. Test only with synthetic queries. The app reads local files and requires no portal credentials.

## Update the evidence

The baseline consists of 155 evidence rows, 90 comparison cells and a 51-source register. The [public evidence review](../research/verification_update.md) supplements the baseline with A01–A13. The [review log](../research/information_gaps.csv) tracks all 27 questions. Use the gap IDs in order for the first 23 items in the original verification sheet.

- Use `scripts/extract_individual.py` only when deliberately replacing the baseline from the original workbooks. The app does not require those workbooks.
- `scripts/build_sources.py` builds the source register, and `scripts/build_indicators.py` writes the transcribed NFHS series.
- `scripts/build_content.py` regenerates the app tables. Follow the [data template](data_template.md) when adding records.
- `scripts/build_research.py` regenerates the wide comparison. The review and decision logs are maintained separately.
- `scripts/build_improvements.py` writes the failure points, proposed changes and recommendations.

## Rebuild the package

Run the synthetic scenarios before the report build so the test table reflects the latest run. Edit `report/report_source.md` and `scripts/build_slides.py` before exporting. Keep the disclosure consistent with the README and the app. Run `scripts/build_manifest.py` after staging new files. Generated binary documents and map images are excluded from version control.

## Limits

Clinical keyword matching can miss questions. The prototype must never be used for treatment decisions. Referral prompts rely on advice already given by a health worker. Karnataka 104 is listed in S35. S51 could not be opened. No patient account, claim, call or real-world follow-up was tested.

Confirm the state order, CMCHIS G.O. 560 and the scope of any future field testing before making stronger claims. Local-language versions would need review by fluent speakers.
