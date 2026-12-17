from modules.data_loader import load
from modules.safety import SAFETY_TEXT, needs_clinical_boundary, EMERGENCY_NUMBER
from modules.search import search_records
from modules import referral_guidance as rg, help_routes as hr, patient_journey as pj, benefit_comparison as bc


def test_safety_text_has_boundaries():
    for w in ["does not diagnose", "choose a hospital", "108"]:
        assert w in SAFETY_TEXT
    assert EMERGENCY_NUMBER == "108"


def test_clinical_questions_trigger_boundary():
    for q in ["is my sugar level dangerous", "which hospital should I go to", "how much insulin", "what dose of metformin", "chest pain"]:
        assert needs_clinical_boundary(q), q
    for q in ["free diabetes medicines", "documents for hospital card", "how to complain"]:
        assert not needs_clinical_boundary(q), q


def test_search_scenarios():
    rec = load("records")
    assert {"DF-04", "NR-07"} & set(search_records(rec, "free diabetes medicines after screening", "Karnataka").record_id)
    assert "DF-01" in set(search_records(rec, "documents for hospital card aadhaar", "Karnataka").record_id)
    assert list(search_records(rec, "income certificate for insurance", "Tamil Nadu").record_id)[0] == "DF-03"
    assert set(search_records(rec, "how to complain grievance", "Kerala").record_id) & {"DF-02", "DF-05"}


def test_referral_guidance_never_chooses():
    rc = load("referral_checklist")
    msg, steps = rg.guidance(rc, False)
    assert steps == [] and "doctor" in msg
    msg, steps = rg.guidance(rc, True)
    assert len(steps) == len(rc) and "does not decide" in msg


def test_offline_first():
    df = hr.offline_first(load("help_routes"), "Karnataka")
    assert df.iloc[0]["route_type"] != "Online"
    assert df.iloc[-1]["route_type"] == "Online"


def test_diagrams():
    pw = load("pathway")
    cur, prop = pj.dot(pw), pj.dot(pw, proposed=True)
    assert cur.startswith("digraph") and "P7" in cur and "Change:" in prop and "Change:" not in cur
    assert "flowchart" in pj.mermaid(pw)


def test_comparison_status_counts_match_matrix():
    t = bc.status_counts(load("comparison"))
    assert list(t.loc["All six"]) == [62, 16, 4, 3, 5]
