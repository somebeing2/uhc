"""Group A - Inclusive UHC and Digital Access: Karnataka diabetes follow-up navigation prototype.

Run the group prototype with streamlit run app.py
"""
from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from modules import benefit_comparison as bc
from modules import help_routes as hr
from modules import patient_journey as pj
from modules import referral_guidance as rg
from modules.data_loader import ROOT, load, resolve_sources
from modules.safety import SAFETY_TEXT, boundary_message
from modules.search import search_records

st.set_page_config(page_title="Diabetes Follow-up and Benefits Navigator (prototype)", layout="wide", initial_sidebar_state="collapsed")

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
        st.caption("Source: none located (see the Sources page).")
        return
    for r in rows.itertuples():
        link = f"[{r.title}]({r.url})" if r.url else r.title
        st.markdown(f"- {r.source_id}: {link}, {r.publisher}. Status: **{r.verification_status}**. Accessed {r.date_accessed}.")


def record_card(r) -> None:
    with st.container(border=True):
        st.markdown(f"### {r.title}")
        st.markdown(f"**State:** {r.state}  |  **Benefit type:** {r.benefit_type}  |  **Journey stage:** {r.journey_stage}  |  **Status:** {r.verification_status} (checked {r.date_verified})")
        st.write(r.plain_language_summary)
        st.markdown(f"**What you can do:** {r.what_you_can_do}")
        c1, c2 = st.columns(2)
        c1.markdown(f"**Who is eligible:** {r.who_is_eligible}")
        c2.markdown(f"**Documents:** {r.documents_needed}")
        c1.markdown(f"**In person / assisted:** {r.offline_assisted_route}")
        c2.markdown(f"**Online:** {r.online_route}")
        st.markdown(f"**Complaints:** {r.grievance_route}")
        st.warning(f"Not yet confirmed: {r.fields_to_be_confirmed}")
        with st.expander("Sources for this record"):
            sources_block(r.source_ids)
            st.markdown(f"Official page: {r.official_url}")


st.title("Diabetes follow-up and health benefits navigator")
st.caption("Group A · Karnataka diabetes follow-up · Comparison dated 17 December 2026 · Public evidence review updated 29 December 2026")
with st.expander("What could be checked without signing in?"):
    st.markdown((ROOT / "research" / "verification_update.md").read_text(encoding="utf-8"))
st.markdown(f"<div class='notice'>{SAFETY_TEXT}</div>", unsafe_allow_html=True)

PAGES = ["Overview", "Find help", "Patient journey", "Referral checklist", "Benefit comparison", "Get help (online and offline)", "Indicators", "Sources and method"]
page = st.radio("Section", PAGES, horizontal=True, label_visibility="collapsed")

if page == "Overview":
    st.header("What this prototype does")
    st.markdown("""
- Helps a person in Karnataka who has been screened for diabetes or high blood pressure find the next step: free medicines at the Ayushman Arogya Mandir, follow-up, referral and hospital cover under AB-ArK.
- Shows the same information for Kerala and Tamil Nadu so the group can compare (six cases, 15 criteria).
- Puts in-person and phone help first, for people who cannot use the internet.
- Every record links to its official source and shows what is **not** yet confirmed.
- It never diagnoses, reads test results, gives doses or chooses a hospital.
""")
    c = st.columns(4)
    c[0].metric("Navigation records", len(D["records"]))
    c[1].metric("Comparison cells", len(D["comparison"]))
    c[2].metric("Sources in register", len(SRC))
    c[3].metric("Pathway steps", len(D["pathway"]))

elif page == "Find help":
    st.header("Find help")
    state = st.selectbox("State", ["All", "Karnataka", "Kerala", "Tamil Nadu"], index=1)
    q = st.text_input("What do you need? (for example: free diabetes medicines, documents for hospital card, complaint)")
    msg = boundary_message(q)
    if msg:
        st.error(msg)
    res = search_records(D["records"], q, state)
    st.caption(f"{len(res)} record(s)")
    for r in res.itertuples():
        record_card(r)

elif page == "Patient journey":
    st.header("Karnataka diabetes follow-up pathway")
    view = st.radio("View", ["Current (what sources show today)", "Proposed (group recommendations)"], horizontal=True)
    proposed = view.startswith("Proposed")
    st.graphviz_chart(pj.dot(D["pathway"], proposed=proposed))
    if proposed:
        st.info("Proposed changes I1 to I5 are recommendations for the responsible institutions. None is in place today.")
    st.dataframe(D["pathway"], hide_index=True, use_container_width=True)
    stage = st.selectbox("Show records for a step", pj.stages(D["pathway"]))
    for r in pj.records_for_stage(D["records"], stage.split()[0]).itertuples():
        record_card(r)
    with st.expander("Mermaid source"):
        st.code(pj.mermaid(D["pathway"]), language="text")

elif page == "Referral checklist":
    st.header("After a doctor refers you for hospital care (Karnataka, AB-ArK)")
    referred = st.checkbox("A doctor or health worker has told me to go to a hospital")
    msg, steps = rg.guidance(D["referral_checklist"], referred)
    st.info(msg)
    for s in steps:
        st.markdown(f"- {s}")
    st.subheader("Types of facility in the pathway (no facility is named or chosen)")
    st.dataframe(D["facility_types"], hide_index=True, use_container_width=True)

elif page == "Benefit comparison":
    st.header("Six-case comparison: two benefit types in three states")
    st.caption("17 December baseline from 155 evidence rows and 45 sources. See the public evidence review above for later checks.")
    bt = st.radio("Benefit type", bc.BENEFIT_TYPES, horizontal=True)
    st.dataframe(bc.wide(D["comparison"], bt), hide_index=True, use_container_width=True)
    st.subheader("Cell status by case")
    st.dataframe(bc.status_counts(D["comparison"]), use_container_width=True)

elif page == "Get help (online and offline)":
    st.header("Ways to get help")
    state = st.selectbox("State", ["Karnataka", "Kerala", "Tamil Nadu"])
    low = st.checkbox("I have little or no internet access", value=True)
    df = hr.offline_first(D["help_routes"], state) if low else hr.routes(D["help_routes"], state)
    st.dataframe(df.drop(columns=["route_id"]), hide_index=True, use_container_width=True)
    st.caption("Only routes stated in an official or tagged source are shown. 'Not found' means the route was searched for and not found.")

elif page == "Indicators":
    st.header("Diabetes and blood pressure in the three states (NFHS-6, 2023-24)")
    ind = D["indicators"].copy()
    ind["value_num"] = pd.to_numeric(ind["value"], errors="coerce")
    name = st.selectbox("Indicator", sorted(ind["indicator_name"].unique()))
    sub = ind[(ind["indicator_name"] == name) & (ind["survey_round"] == "NFHS-6")]
    fig = px.bar(sub, x="geography", y="value_num", color="area", barmode="group", text="value", labels={"value_num": "%", "geography": "State"})
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Source: S46, NFHS-6 State Fact Sheets (Verified). NFHS-5 totals are shown in the full table.")
    with st.expander("Full indicator table"):
        st.dataframe(ind.drop(columns=["value_num"]), hide_index=True, use_container_width=True)

elif page == "Sources and method":
    st.header("Sources and method")
    st.markdown("The original comparison uses S01–S45. The group register adds S46–S51. The separate review above lists A01–A13. A source marked Verified does not imply that a transaction succeeded.")
    st.subheader("AI assistance and manual verification")
    st.write("We used ChatGPT to cross-check the report, source references, data tables and prototype test results. The work was also checked manually. AI tools assisted with drafting, coding and testing. The team takes responsibility for the final content and conclusions.")
    st.dataframe(SRC["verification_status"].value_counts().rename("count"), use_container_width=True)
    st.dataframe(SRC[["source_id", "title", "publisher", "verification_status", "date_accessed", "url"]], hide_index=True, use_container_width=True)
    st.subheader("Synthetic test scenarios")
    st.dataframe(D["test_scenarios"], hide_index=True, use_container_width=True)
