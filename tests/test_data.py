import pandas as pd
from modules.data_loader import load, split_ids, TABLES, DATA_DIR
from modules import benefit_comparison as bc

STATUSES = {"Verified", "Needs confirmation", "Not located"}


def test_all_tables_load():
    for name in TABLES:
        assert not load(name).empty, name


def test_record_count_between_6_and_10():
    assert 6 <= len(load("records")) <= 10


def test_every_record_has_source_status_and_date():
    rec, src = load("records"), load("sources")
    ids = set(src["source_id"])
    for r in rec.itertuples():
        assert r.source_ids and all(s in ids for s in split_ids(r.source_ids)), r.record_id
        assert r.verification_status in STATUSES
        assert r.last_verified == "2026-12-17"


def test_source_register_metadata():
    src = load("sources")
    for col in ["title", "publisher", "date_accessed", "verification_status"]:
        assert (src[col] != "").all(), col
    assert set(src["verification_status"]) <= STATUSES
    assert src["source_id"].is_unique
    assert src.loc[src["verification_status"] != "Not located", "url"].str.startswith("http").all()


def test_all_cited_ids_exist():
    ids = set(load("sources")["source_id"])
    for name in ["records", "comparison", "help_routes", "pathway", "referral_checklist", "facility_types", "indicators"]:
        col = "source_id" if name == "indicators" else "source_ids"
        for v in load(name)[col]:
            assert all(s in ids for s in split_ids(v)), (name, v)


def test_no_duplicate_indicators():
    ind = load("indicators")
    assert ind["indicator_id"].is_unique
    assert not ind.duplicated(["geography", "area", "survey_round", "indicator_code"]).any()
    assert pd.to_numeric(ind["value"], errors="coerce").notna().all()


def test_old_duplicate_indicator_file_removed():
    assert not (DATA_DIR / "state_indicators.csv").exists()


def test_comparison_exactly_two_benefits_identical_fields():
    cmp = load("comparison")
    assert sorted(cmp["benefit"].unique()) == ["JSSK", "JSY"]
    assert bc.check_identical_fields(cmp)
    assert set(cmp["verification_status"]) <= STATUSES
    assert len(cmp) == 2 * 3 * len(bc.FIELD_LABELS)


def test_synthetic_facilities_isolated_and_labelled():
    syn = pd.read_csv(DATA_DIR / "synthetic" / "facilities_demo_SYNTHETIC.csv").fillna("")
    assert syn["record_status"].str.contains("SYNTHETIC").all()
    assert not (DATA_DIR / "facilities.csv").exists()
    assert (load("facility_types")["is_named_facility"] == "No").all()


def test_help_routes_offline_and_online_present():
    h = load("help_routes")
    for state in ["Karnataka", "Kerala", "Tamil Nadu"]:
        types = set(h[h["state"] == state]["route_type"])
        assert any(t.startswith("Phone") for t in types), state
        assert "Facility service" in types or any(t.startswith("Assisted") for t in types), state
    assert "Online" in set(h["route_type"])
    assert not h["contact_or_place"].str.contains(r"\b104\b").any()


def test_journey_has_seven_stages():
    assert list(load("pathway")["stage_id"]) == [f"J{i}" for i in range(1, 8)]
