"""Group A - Inclusive UHC and Digital Access: maternal and newborn navigation prototype.

Starter UI and styling by Athul Krishna V K (16 Dec 2026). Restructured on 17 Dec 2026 by
Kevin Joseph (interim coordinator) to use verified, source-linked data and the tested modules/.
Run:  streamlit run app.py
"""
from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from modules import benefit_comparison as bc
from modules import help_routes as hr
from modules import patient_journey as pj
from modules import referral_guidance as rg
from modules.data_loader import load, resolve_sources
from modules.safety import SAFETY_TEXT, boundary_message
from modules.search import search_records

st.set_page_config(page_title="Maternal & Newborn Care Navigator (prototype)", layout="wide", initial_sidebar_state="collapsed")

st.markdown(
    """
<style>
.block-container {padding-top: 1.6rem; padding-bottom: 2.5rem; max-width: 1200px;}
h1, h2, h3 {color: #183B35;}
html, body, [class*="css"] {font-size: 17px;}
.notice {background: #FFF8E8; border-left: 5px solid #B7791F; padding: 12px 15px; border-radius: 4px; color: #3D2E0F;}
.muted {color: #4A5A55; font-size: .92rem;}
div[role="radiogroup"] {display: flex; flex-wrap: wrap; gap: 8px; padding: 10px 0;}
div[role="radiogroup"] label {background-color: #F1F5F2 !important; border: 1px solid #9FB8AB !important; border-radius: 9px !important; padding: 9px 14px !important;}
div[role="radiogroup"] label p {color: #183B35 !important; font-weight: 600 !important;}
div[role="radiogroup"] label:has(input:checked) {background-color: #183B35 !important;}
div[role="radiogroup"] label:has(input:checked) p {color: #FFFFFF !important;}
div[role="radiogroup"] label:focus-within {outline: 3px solid #1D4ED8; outline-offset: 2px;}
</style>
""",
    unsafe_allow_html=True,
)


@st.cache_data
def data():
    return {k: load(k) for k in ["records", "comparison", "help_routes", "pathway", "referral_checklist", "facility_types", "indicators", "sources", "test_scenarios"]}


D = data()
SRC = D["sources"]


def sources_block(ids: str) -> None:
    rows = resolve_sources(ids, SRC)
    if rows.empty:
        st.caption("Source: none located (see Sources page and information gaps).")
        return
    for r in rows.itertuples():
        link = f"[{r.title}]({r.url})" if r.url else r.title
        st.markdown(f"- {link}, {r.publisher} ({r.publication_date}). Status: **{r.verification_status}**. Accessed {r.date_accessed}.")


def record_card(r) -> None:
    with st.container(border=True):
        st.markdown(f"### {r.title}")
        st.markdown(f"**State:** {r.state}  |  **Journey stage:** {r.journey_stage}  |  **Status:** {r.verification_status}")
        st.write(r.plain_language_summary)
        st.markdown(f"**What you can do:** {r.what_you_can_do}")
        c1, c2 = st.columns(2)
        c1.markdown(f"**In person / phone help:** {r.offline_assisted_route}")
        c2.markdown(f"**Online:** {r.online_route}")
        st.markdown(f"**Papers to ask about:** {r.documents_to_ask_about}")
        st.info(r.safety_note)
        with st.expander("Sources for this record"):
            sources_block(r.source_ids)


st.title("Maternal & Newborn Care Navigator")
st.markdown('<p class="muted">Prototype for a rural Karnataka setting (Raichur district) with comparison to Kerala and Tamil Nadu. Group A, South Region Internship. Not an official government service.</p>', unsafe_allow_html=True)
st.markdown(f'<div class="notice" role="note"><strong>Safety:</strong> {SAFETY_TEXT}</div>', unsafe_allow_html=True)

PAGES = ["Overview", "Find help", "Patient journey", "Referral checklist", "Benefit comparison", "Get help (online and offline)", "Indicators", "Sources and method"]
page = st.radio("Choose a page", PAGES, horizontal=True)
st.divider()

if page == "Overview":
    st.header("What this prototype does")
    st.markdown(
        "- Explains, in plain language, the steps from finding out about a pregnancy to care after birth.\n"
        "- Shows two benefits side by side in three states: **JSSK** (free delivery and newborn care) and **JSY** (cash help for institutional delivery).\n"
        "- Lists in-person, phone and online help, so people without a smartphone are not left out.\n"
        "- Links every record to an official or clearly labelled source with its verification status."
    )
    st.header("What it does not do")
    st.markdown("- It does not diagnose, rate risk, or choose a hospital.\n- It does not list named facilities: no verified facility directory was available, so only facility *types* are shown.\n- It does not confirm anyone's eligibility. Staff decide eligibility.")
    c1, c2, c3 = st.columns(3)
    c1.metric("Navigation records", len(D["records"]))
    c2.metric("Benefits compared", f"{D['comparison']['benefit'].nunique()} x {D['comparison']['state'].nunique()} states")
    c3.metric("Sources in register", len(SRC))

elif page == "Find help":
    st.header("Find help")
    q = st.text_input("Type what you need (for example: register pregnancy, free delivery, cash, ambulance)")
    state = st.selectbox("State", ["All", "Karnataka", "Kerala", "Tamil Nadu"])
    msg = boundary_message(q)
    if msg:
        st.error(msg)
    res = search_records(D["records"], q, state)
    st.caption(f"{len(res)} record(s) found")
    for r in res.itertuples():
        record_card(r)

elif page == "Patient journey":
    st.header("The maternal and newborn journey")
    st.caption("One-page map: each stage, who helps in person, the digital route and the benefit touchpoint.")
    st.graphviz_chart(pj.dot(D["pathway"]))
    with st.expander("Mermaid source (for the report)"):
        st.code(pj.mermaid(D["pathway"]), language="text")
    st.dataframe(D["pathway"].drop(columns=["source_ids"]), hide_index=True, use_container_width=True)
    choice = st.selectbox("See records for a stage", pj.stages(D["pathway"]))
    for r in pj.records_for_stage(D["records"], choice.split(" ")[0]).itertuples():
        record_card(r)

elif page == "Referral checklist":
    st.header("Referral checklist (after a health worker has advised referral)")
    advised = st.radio("Has a health worker or doctor advised you to go to another facility?", ["Yes", "No / not sure"], horizontal=True)
    g = rg.guidance(D["referral_checklist"], advised == "Yes")
    st.info(g["scope"])
    if g["message"]:
        st.warning(g["message"])
    for s in g["steps"]:
        st.checkbox(s, key=s)
    st.subheader("Facility types (no named facilities)")
    st.dataframe(D["facility_types"], hide_index=True, use_container_width=True)

elif page == "Benefit comparison":
    st.header("JSSK and JSY in Karnataka, Kerala and Tamil Nadu")
    st.caption("Same eleven fields for each benefit and state. Brackets show verification status and source IDs. 'Not located' means no official source was found on 17 Dec 2026.")
    b = st.radio("Benefit", bc.BENEFITS, horizontal=True, format_func=lambda x: {"JSSK": "JSSK - free delivery and newborn care", "JSY": "JSY - cash help for institutional delivery"}[x])
    st.dataframe(bc.wide(D["comparison"], b), use_container_width=True, height=560)
    st.subheader("Verification status counts")
    st.dataframe(bc.status_counts(D["comparison"]), use_container_width=True)

elif page == "Get help (online and offline)":
    st.header("Ways to get help")
    state = st.selectbox("State", ["Karnataka", "Kerala", "Tamil Nadu"])
    low_digital = st.checkbox("I do not have a smartphone or internet (show in-person and phone help first)", value=True)
    df = hr.offline_first(D["help_routes"], state) if low_digital else hr.routes(D["help_routes"], state)
    st.dataframe(df.drop(columns=["route_id"]), hide_index=True, use_container_width=True)
    st.caption("Only contacts found in an official source are shown. Karnataka 104 is not shown because its official page could not be verified.")

elif page == "Indicators":
    st.header("Survey indicators (NFHS)")
    ind = D["indicators"].copy()
    ind["value_num"] = pd.to_numeric(ind["value"], errors="coerce")
    pct = ind[(ind["unit"] == "percent") & (ind["survey_round"] == "NFHS-6") & (ind["area"] == "Total")]
    code = st.selectbox("Indicator", sorted(pct["indicator_name"].unique()))
    fig = px.bar(pct[pct["indicator_name"] == code], x="geography", y="value_num", text="value", labels={"value_num": "%", "geography": "State"}, title=f"{code} (NFHS-6, 2023-24)")
    st.plotly_chart(fig, use_container_width=True)
    st.subheader("Raichur district baseline (NFHS-5, needs confirmation)")
    st.dataframe(ind[ind["geography_level"] == "District"][["indicator_name", "value", "unit", "survey_round", "verification_status"]], hide_index=True, use_container_width=True)
    with st.expander("Full indicator table"):
        st.dataframe(ind.drop(columns=["value_num"]), hide_index=True, use_container_width=True)

elif page == "Sources and method":
    st.header("Sources and method")
    st.markdown("Every record cites IDs from the source register. Status: **Verified** (opened and checked on 17 Dec 2026), **Needs confirmation** (secondary, outdated or not fully opened), **Not located** (no official source found).")
    st.dataframe(SRC["verification_status"].value_counts().rename("count"), use_container_width=True)
    st.dataframe(SRC[["source_id", "title", "publisher", "publication_date", "verification_status", "url"]], hide_index=True, use_container_width=True)
    st.subheader("Synthetic test scenarios")
    st.dataframe(D["test_scenarios"], hide_index=True, use_container_width=True)
