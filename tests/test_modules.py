from modules.data_loader import load
from modules.safety import SAFETY_TEXT, needs_clinical_boundary, boundary_message
from modules.search import search_records
from modules import referral_guidance as rg, help_routes as hr, patient_journey as pj, benefit_comparison as bc


def test_safety_text_present_in_every_record_and_app():
    assert "does not diagnose" in SAFETY_TEXT and "108" in SAFETY_TEXT
    assert load("records")["safety_note"].str.contains("does not diagnose").all()
    app = open("app.py", encoding="utf-8").read()
    assert "SAFETY_TEXT" in app and "boundary_message" in app


def test_clinical_questions_trigger_boundary():
    for q in ["which hospital should I go to", "I have bleeding", "is it dangerous", "am I high risk"]:
        assert needs_clinical_boundary(q), q
    for q in ["register pregnancy", "JSSK Kerala", "cash help"]:
        assert boundary_message(q) is None, q


def test_search_scenarios():
    rec = load("records")
    assert {"R01", "R02"} <= set(search_records(rec, "register pregnancy antenatal", "Karnataka")["record_id"])
    assert "R08" in set(search_records(rec, "JSSK", "Kerala")["record_id"])
    assert "R09" in set(search_records(rec, "pregnancy registration tracking", "Tamil Nadu")["record_id"])
    assert "R03" in set(search_records(rec, "high risk referral", "Karnataka")["record_id"])


def test_referral_guidance_never_selects_destination():
    t = load("referral_checklist")
    g = rg.guidance(t, True)
    assert len(g["steps"]) == 6 and "decided by them" in g["scope"]
    assert rg.guidance(t, False)["steps"] == []


def test_offline_first_ordering():
    df = hr.offline_first(load("help_routes"), "Tamil Nadu")
    assert df.iloc[0]["route_type"] == "Assisted (in person)"
    assert df.iloc[-1]["route_type"] != "Assisted (in person)"


def test_mermaid_and_wide_table():
    assert pj.mermaid(load("pathway")).startswith("flowchart LR")
    w = bc.wide(load("comparison"), "JSY")
    assert list(w.columns) == ["Karnataka", "Kerala", "Tamil Nadu"] and len(w) == 11
