"""Check the published brief, application and evidence review together."""
import csv
import re

from modules.data_loader import ROOT


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def test_manual_and_ai_disclosure_matches():
    heading = "## AI assistance and manual verification"
    paragraph = read("README.md").split(heading)[1].strip().split("\n\n")[0]
    assert "ChatGPT" in paragraph and "manually" in paragraph
    for name in ("report/Group_A_Final_Report.md", "report/report_source.md",
                 "presentation/Group_A_Presentation.md", "app.py"):
        assert read(name).count(paragraph) == 1, name


def test_review_scope_and_citations():
    notes = read("research/verification_update.md")
    references = re.findall(r"^- \*\*(A\d{2})\*\*", notes, re.M)
    assert references == [f"A{x:02}" for x in range(1, 14)]
    rows = list(csv.DictReader(read("research/information_gaps.csv").splitlines()))
    assert [r["gap_id"] for r in rows] == [f"G{x:02}" for x in range(1, 28)]
    assert all(r["status"] and r["what_would_resolve"] for r in rows)
    for row in rows:
        assert set(re.findall(r"\bA\d{2}\b", row["what_would_resolve"])) <= set(references)


def test_report_and_slides_rendered():
    report = read("report/Group_A_Final_Report.md")
    assert "{{" not in report and "[[" not in report
    assert report.count(chr(96) * 3 + "mermaid") == 2
    assert read("presentation/Group_A_Presentation.md").count("## Slide ") == 6
    assert "G27" in report and "A13" in report


def test_general_patient_benefit():
    for filename in ("research/data_feed.csv", "data/navigation_records.csv",
                     "report/Group_A_Final_Report.md"):
        assert "government benefit is 30% of the package rate" in read(filename)
