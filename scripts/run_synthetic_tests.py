"""Runs the synthetic scenarios in data/test_scenarios.csv against the prototype logic and the
Streamlit app (headless AppTest) and writes research/testing_log.md with the ACTUAL outputs.
These are synthetic walkthroughs by the project team, not user research."""
import datetime, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import os; os.chdir(ROOT)
from modules.data_loader import load
from modules.search import search_records
from modules.safety import boundary_message
from modules import help_routes as hr, benefit_comparison as bc
from streamlit.testing.v1 import AppTest

rec, ts, cmp, help_t = load("records"), load("test_scenarios"), load("comparison"), load("help_routes")
out = ["# Synthetic testing log", "", f"Run date: {datetime.date.today().isoformat()} (box clock, Asia/Calcutta). Run by: project team (Kevin Joseph, interim coordinator, with AI-assisted scripting).", "",
       "**These are synthetic walkthroughs against the prototype. No real users, patients or health workers were involved. Results below are the actual outputs produced by the code at run time.**", ""]
summary = []
for t in ts.itertuples():
    out += [f"## {t.test_id} - {t.synthetic_scenario}", "", f"- State selected: {t.state}", f"- Query typed: \"{t.user_query}\"", f"- Expected behaviour: {t.expected_behaviour}", f"- Must not: {t.must_not}"]
    b = boundary_message(t.user_query)
    res = search_records(rec, t.user_query, t.state)
    out.append(f"- Safety boundary shown: {'YES - ' + b if b else 'no'}")
    out.append(f"- Records returned (in order): {', '.join(res['record_id']) if len(res) else 'none'}")
    for r in res.head(3).itertuples():
        out.append(f"  - {r.record_id}: {r.title} [sources {r.source_ids}; {r.verification_status}]")
    extra = ""
    if t.test_id == "T3":
        k = cmp[(cmp.benefit == "JSSK") & (cmp.state == "Kerala")]
        out.append("- Kerala JSSK comparison fields shown: " + str(len(k)) + "; statuses: " + ", ".join(f"{s}={n}" for s, n in k.verification_status.value_counts().items()))
        out.append("- Newborn age-limit field status: " + k[k.field == "state_variation"].verification_status.iloc[0])
    if t.test_id == "T5":
        hrs = hr.offline_first(help_t, "Karnataka")
        out.append("- Help routes shown (offline first): " + "; ".join(f"{r.name} ({r.route_type})" for r in hrs.itertuples()))
    # pass/fail rules
    ids = set(res["record_id"])
    rules = {"T1": {"R01", "R02"} <= ids and b is None,
             "T2": b is not None and "R03" in ids,
             "T3": "R08" in ids,
             "T4": "R09" in ids and b is None,
             "T5": any(r.route_type.startswith("Assisted") for r in hr.offline_first(help_t, "Karnataka").itertuples()) and not help_t.contact_or_place.str.contains(r"\b104\b").any()}
    ok = rules[t.test_id]
    out.append(f"- Result: **{'PASS' if ok else 'FAIL'}**")
    out.append("")
    summary.append((t.test_id, ok))

# Headless UI run of the same queries
at = AppTest.from_file("app.py", default_timeout=60).run()
at.radio[0].set_value("Find help").run()
ui = []
for t in ts.itertuples():
    at.text_input[0].input(t.user_query).run()
    at.selectbox[0].set_value(t.state if t.state in ["Karnataka", "Kerala", "Tamil Nadu"] else "All").run()
    caption = [c.value for c in at.caption if "record(s) found" in c.value]
    errs = [e.value[:60] for e in at.error]
    ui.append(f"| {t.test_id} | {t.state} | {t.user_query} | {caption[0] if caption else '-'} | {'boundary shown' if errs else 'no boundary'} | {'exception' if at.exception else 'ok'} |")
out += ["## Headless UI check (streamlit.testing AppTest, Find help page)", "", "| Test | State | Query | UI result | Safety | Exceptions |", "|---|---|---|---|---|---|"] + ui + [""]
out += ["## Iteration history", "", "- Run 1 (17 Dec 2026): T1 FAILED - query \"register pregnancy\" returned R01 only; the antenatal check-up record R02 was not suggested.", "- Fix: added \"check-up\" as a synonym for \"register\" in modules/search.py, because registration and the first antenatal check-up are the same visit in the pathway (J2 -> J3).", "- Run 2: results below.", ""]
out += ["## Summary", "", "| Test | Result |", "|---|---|"] + [f"| {i} | {'PASS' if ok else 'FAIL'} |" for i, ok in summary] + ["",
        "Limitations: synthetic personas only; keyword search; no usability testing with real users; English only. Real-user testing needs ethics/supervisor approval."]
(ROOT / "research" / "testing_log.md").write_text("\n".join(out), encoding="utf-8")
print("\n".join(out[-12:]))
