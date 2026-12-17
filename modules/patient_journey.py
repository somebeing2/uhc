"""Journey stages for the maternal and newborn pathway, and a Mermaid diagram generated from data/pathway.csv."""
from __future__ import annotations
import pandas as pd


def stages(pathway: pd.DataFrame) -> list[str]:
    return [f"{r.stage_id} {r.stage_name}" for r in pathway.itertuples()]


def records_for_stage(records: pd.DataFrame, stage_id: str) -> pd.DataFrame:
    return records[records["journey_stage"].str.startswith(stage_id)]


def mermaid(pathway: pd.DataFrame) -> str:
    lines = ["flowchart LR"]
    ids = list(pathway["stage_id"])
    for r in pathway.itertuples():
        lines.append(f'    {r.stage_id}["{r.stage_id}: {r.stage_name}"]')
    for a, b in zip(ids, ids[1:]):
        lines.append(f"    {a} --> {b}")
    lines.append('    H["Assisted route at every stage: ASHA / ANM / VHN-UHN / health centre; emergency 108"]')
    lines.append("    H -.-> J2 & J4 & J5 & J6")
    return "\n".join(lines)


def dot(pathway: pd.DataFrame) -> str:
    """Graphviz DOT version of the journey (rendered natively by st.graphviz_chart)."""
    lines = ['digraph G {', 'rankdir=LR; node [shape=box, style="rounded,filled", fillcolor="#E8F1EC", fontname="Helvetica"];']
    ids = list(pathway["stage_id"])
    for r in pathway.itertuples():
        lines.append(f'{r.stage_id} [label="{r.stage_id}\\n{r.stage_name}"];')
    for a, b in zip(ids, ids[1:]):
        lines.append(f"{a} -> {b};")
    lines.append('H [label="Assisted route at every stage:\\nASHA / ANM / VHN-UHN / health centre\\nEmergency: 108", fillcolor="#FFF3D6"];')
    for s in ["J2", "J4", "J5", "J6"]:
        lines.append(f"H -> {s} [style=dashed];")
    lines.append("}")
    return "\n".join(lines)
