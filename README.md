# Group A - Inclusive UHC and Digital Access (South Region Internship)

Maternal and newborn care navigation for a rural Karnataka setting (**Raichur district**), with a structured comparison of **two benefits - JSSK and JSY - across Karnataka, Kerala and Tamil Nadu**.

**Research question.** How can a person in a defined Karnataka setting move from recognising a maternal or newborn health need to receiving appropriate care, accessing relevant benefits, completing referrals and continuing follow-up, while receiving support when digital access is difficult?

- Working repository: https://github.com/somebeing2/uhc (branch `kevin-project`)
- Upstream starter (read-only): https://github.com/AthulKrishnaVK/uhc
- Status date: 17 December 2026

## Safety boundary
The prototype gives information about services and benefits only. **It does not diagnose, judge how serious a problem is, or choose a hospital.** Users are told to follow their ASHA, ANM, nurse or doctor and to call 108 in an emergency (108 verified for all three states: S08, S16, S09). Questions that ask for a clinical judgement trigger a boundary message (`modules/safety.py`).

## Setup
```bash
git clone https://github.com/somebeing2/uhc.git
cd uhc
git checkout kevin-project
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py               # opens http://localhost:8501
python -m pytest -q                # 19 tests: data, modules, headless app
```
Tested on Python 3.13.5 with the pinned versions in `requirements.txt`.

To rebuild the report DOCX/PDF, slides and journey-map figure: `pip install -r requirements-docs.txt`, then follow `docs/technical_handover.md`.

## Repository layout
| Path | Contents |
|---|---|
| `app.py` | Streamlit UI (8 pages) |
| `modules/` | Tested logic: data loading, search, journey, referral checklist, benefit comparison, help routes, safety |
| `data/` | Prototype tables (10 navigation records, comparison, help routes, pathway, indicators, etc.). `data/synthetic/` holds the old demo facilities, labelled SYNTHETIC and not used by the app |
| `research/` | Source register, evidence matrix, information gaps, decision log, contribution record, testing log, comparison (wide), starter evidence brief |
| `docs/` | Data dictionary, journey map, failure points, technical handover |
| `report/` | Consolidated report (Markdown source; DOCX/PDF are generated) |
| `presentation/` | Six-slide deck (Markdown source; PPTX is generated) |
| `scripts/` | Generators for data tables, research files, testing log, report, slides and figures |
| `tests/` | pytest suite |

See `FILE_MANIFEST.md` for every file and `docs/data_dictionary.md` for every column.

## Evidence rules used
Official sources first (NFHS fact sheets, PIB/parliamentary answers, state health department and NHM portals). Each source has a publisher, URL, date accessed (17 Dec 2026) and a status: **Verified**, **Needs confirmation** or **Not located**. Programme design (what a guideline says) is kept separate from implementation (what surveys and administrative data show). No facilities, amounts, contacts, interviews or test results were invented.

## Contributions
See `research/contribution_record.csv`. Athul Krishna V K wrote the starter prototype. Kevin Joseph (interim coordinator) completed this package, including work originally assigned to the team leader Sathyanarayana V, who was unavailable. Kevin used an AI assistant for drafting, source retrieval and coding.
