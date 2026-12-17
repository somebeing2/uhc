"""Journey stages for the Karnataka diabetes follow-up pathway (data/pathway.csv), with current and proposed diagrams."""
from __future__ import annotations
import textwrap
import pandas as pd


def stages(pathway: pd.DataFrame) -> list[str]:
    return [f"{r.stage_id} {r.stage_name}" for r in pathway.itertuples()]


def records_for_stage(records: pd.DataFrame, stage_id: str) -> pd.DataFrame:
    return records[records["journey_stage"].str.contains(stage_id)]


def _w(s: str, n: int = 34) -> str:
    return "\\n".join(textwrap.wrap(str(s).replace('"', "'"), n))


def dot(pathway: pd.DataFrame, proposed: bool = False) -> str:
    """Graphviz DOT of the current pathway, or of the proposed pathway (adds the proposed change to each step)."""
    lines = ['digraph G {', 'rankdir=TB; node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=10];']
    ids = list(pathway["stage_id"])
    for r in pathway.itertuples():
        if proposed:
            label = f"{r.stage_id} {r.stage_name}\\n--\\nChange: {_w(r.proposed_change)}"
            fill = "#E3F2FD"
        else:
            label = f"{r.stage_id} {r.stage_name}\\nCitizen digital access: {_w(r.citizen_digital_access)}"
            fill = "#FDECEA" if "none" in r.citizen_digital_access.lower() or "only" in r.citizen_digital_access.lower() else "#E8F1EC"
        lines.append(f'{r.stage_id} [label="{label}", fillcolor="{fill}"];')
    for a, b in zip(ids, ids[1:]):
        lines.append(f"{a} -> {b};")
    if proposed:
        lines.append('P7 -> P3 [style=dashed, label="follow-up date set"];')
    lines.append("}")
    return "\n".join(lines)


def mermaid(pathway: pd.DataFrame) -> str:
    lines = ["flowchart TD"]
    ids = list(pathway["stage_id"])
    for r in pathway.itertuples():
        lines.append(f'    {r.stage_id}["{r.stage_id}: {r.stage_name}"]')
    for a, b in zip(ids, ids[1:]):
        lines.append(f"    {a} --> {b}")
    return "\n".join(lines)
