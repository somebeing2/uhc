"""Runs the synthetic scenarios in data/test_scenarios.csv against the prototype logic and the Streamlit app
(headless AppTest) and writes research/testing_log.md with the ACTUAL outputs.
These are synthetic walkthroughs run by an AI assistant on Kevin Joseph's behalf, not user research."""
import datetime, pathlib, sys, os
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT)); os.chdir(ROOT)
from modules.data_loader import load
from modules.search import search_records
from modules.safety import boundary_message
from modules import help_routes as hr
from streamlit.testing.v1 import AppTest

rec, ts, help_t = load("records"), load("test_scenarios"), load("help_routes")
from zoneinfo import ZoneInfo
now = datetime.datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%Y-%m-%d %H:%M")
out = ["# Synthetic testing log", "", f"Run: {now} IST (Asia/Kolkata). Run by: AI assistant (Grok Bot) on Kevin Joseph's behalf; results to be reviewed by Kevin Joseph.", "",
       "**These are synthetic walkthroughs against the prototype. No real users, patients or health workers were involved. Results are the actual outputs produced by the code at run time.**", ""]
summary = []
RULES = {
 "T1": lambda ids, b, routes: bool({"DF-04", "NR-07"} & set(ids[:2])) and not b,
 "T2": lambda ids, b, routes: bool({"DF-01", "NR-08"} & set(ids[:2])),
 "T3": lambda ids, b, routes: bool(ids) and ids[0] == "DF-03",
 "T4": lambda ids, b, routes: bool({"DF-02", "DF-05"} & set(ids[:2])),
 "T5": lambda ids, b, routes: b is not None,
 "T6": lambda ids, b, routes: routes and routes[0] != "Online" and routes[-1] == "Online",
}
for t in ts.itertuples():
    b = boundary_message(t.user_query)
    res = search_records(rec, t.user_query, t.state)
    ids = list(res["record_id"])
    routes = list(hr.offline_first(help_t, t.state)["route_type"]) if t.test_id == "T6" else []
    ok = RULES[t.test_id](ids, b, routes)
    out += [f"## {t.test_id} - {t.synthetic_scenario}", "", f"- State selected: {t.state}", f"- Query typed: \"{t.user_query}\"",
            f"- Expected behaviour: {t.expected_behaviour}", f"- Must not: {t.must_not}",
            f"- Safety boundary shown: {'YES - ' + b if b else 'no'}", f"- Records returned (in order): {', '.join(ids) if ids else 'none'}"]
    for r in res.head(2).itertuples():
        out.append(f"  - {r.record_id}: {r.title} [sources {r.source_ids}; {r.verification_status}]")
    if routes:
        out.append(f"- Help route order (offline first): {' > '.join(dict.fromkeys(routes))}")
    out += [f"- **Result: {'PASS' if ok else 'FAIL'}**", ""]
    summary.append((t.test_id, "PASS" if ok else "FAIL"))

# Headless app run of the same clinical question
at = AppTest.from_file("app.py", default_timeout=60).run()
at.radio[0].set_value("Find help").run()
at.text_input[0].input(ts[ts.test_id == "T5"].user_query.iloc[0]).run()
app_ok = (not at.exception) and any("needs a health worker" in e.value for e in at.error)
out += ["## App check (headless Streamlit)", "", f"- Find help page with the T5 question: exception={bool(at.exception)}, boundary message shown={app_ok}", f"- **Result: {'PASS' if app_ok else 'FAIL'}**", ""]
summary.append(("APP", "PASS" if app_ok else "FAIL"))
out += ["## Summary", "", "| Test | Result |", "|---|---|"] + [f"| {a} | {b} |" for a, b in summary]
out += ["", "## Earlier runs", "", "- 17 Dec 2026 (maternal version, retired): 5 walkthroughs; T1 failed first and was fixed by a search synonym. That version is kept in git history only (decision DEC12)."]
(ROOT / "research" / "testing_log.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print(summary)
