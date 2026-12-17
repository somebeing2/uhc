"""Runs the Streamlit script headlessly with streamlit.testing and visits every page."""
from streamlit.testing.v1 import AppTest

PAGES = ["Overview", "Find help", "Patient journey", "Referral checklist", "Benefit comparison", "Get help (online and offline)", "Indicators", "Sources and method"]


def test_every_page_renders_without_exception():
    at = AppTest.from_file("app.py", default_timeout=60).run()
    assert not at.exception
    for p in PAGES:
        at.radio[0].set_value(p).run()
        assert not at.exception, p


def test_find_help_boundary_message():
    at = AppTest.from_file("app.py", default_timeout=60).run()
    at.radio[0].set_value("Find help").run()
    at.text_input[0].input("is my sugar level dangerous, which hospital should I go to").run()
    assert any("needs a health worker" in e.value for e in at.error)


def test_proposed_journey_view_renders():
    at = AppTest.from_file("app.py", default_timeout=60).run()
    at.radio[0].set_value("Patient journey").run()
    at.radio[1].set_value("Proposed (group recommendations)").run()
    assert not at.exception
