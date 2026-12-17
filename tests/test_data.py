import re
import pandas as pd
from modules.data_loader import load, TABLES, split_ids, ROOT

STATUS_OK = {"Verified (official)", "Partly verified", "Verified (secondary)"}


def test_all_tables_load():
    for k in TABLES:
        assert len(load(k)) > 0, k


def test_record_count_and_fields():
    rec = load("records")
    assert 6 <= len(rec) <= 10
    assert {f"DF-0{i}" for i in range(1, 7)} <= set(rec.record_id)
    for r in rec.itertuples():
        assert r.source_ids and r.verification_status in STATUS_OK and r.date_verified, r.record_id
        assert r.official_url.startswith("http"), r.record_id


def test_cited_ids_exist_in_register():
    src = set(load("sources").source_id)
    for name, col in [("records", "source_ids"), ("pathway", "source_ids"), ("comparison", "source_ids"), ("help_routes", "source_ids"), ("indicators", "source_ids"), ("facility_types", "source_ids")]:
        for v in load(name)[col]:
            for s in split_ids(v):
                assert s in src, (name, s)
    for v in load("referral_checklist").source_ids:
        for s in split_ids(v):
            assert s == "-" or s in src


def test_source_register_complete():
    s = load("sources")
    assert len(s) == 51 and s.source_id.is_unique
    assert set(s.verification_status) <= {"Verified", "Needs confirmation", "Not located"}
    assert (s.url.str.startswith("http")).all()


def test_comparison_structure():
    c = load("comparison")
    assert len(c) == 90 and c.groupby("case_id").size().eq(15).all()
    assert set(c.benefit_type) == {"Hospitalisation assurance", "Community NCD programme"}


def test_evidence_matrix_rows():
    ev = pd.read_csv(ROOT / "research" / "evidence_matrix.csv", dtype=str)
    assert len(ev) == 155


def test_indicators_unique():
    ind = load("indicators")
    assert not ind.duplicated(["indicator_code", "geography", "survey_round", "area"]).any()


def test_no_maternal_or_synthetic_leftovers():
    assert not (ROOT / "data" / "synthetic").exists()
    rec = load("records")
    assert not rec.title.str.contains("JSSK|JSY|maternal", case=False).any()


def test_pathway_has_current_and_proposed():
    pw = load("pathway")
    assert list(pw.stage_id) == [f"P{i}" for i in range(1, 8)]
    assert pw.proposed_change.str.len().gt(0).all()


def test_data_template_matches_records():
    t = pd.read_csv(ROOT / "data" / "data_template.csv", dtype=str)
    assert list(t.columns) == list(load("records").columns)
