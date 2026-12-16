
from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px


# --------------------------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

st.set_page_config(
    page_title="UHC Access Improvement",
    page_icon="",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# --------------------------------------------------
# 2. CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

    .block-container {
        padding-top: 1.8rem;
        padding-bottom: 2.5rem;
        max-width: 1250px;
    }

    h1, h2, h3 {
        color: #183B35;
    }

    .intro {
        color: #52645F;
        font-size: 1.02rem;
    }

    .section-label {
        color: #47766B;
        font-weight: 600;
        letter-spacing: .04em;
        text-transform: uppercase;
        font-size: .78rem;
    }

    div[data-testid="stMetric"] {
        background: #F3F7F5;
        border: 1px solid #DCE8E2;
        padding: 14px;
        border-radius: 8px;
    }

    div[data-testid="stDataFrame"] {
        border: 1px solid #E0E7E3;
        border-radius: 8px;
    }

    .notice {
        background: #FFF8E8;
        border-left: 4px solid #D9A441;
        padding: 12px 15px;
        border-radius: 4px;
        color: #59451C;
    }

    .muted {
        color: #66756F;
        font-size: .88rem;
    }


    /* --------------------------------------------------
       3. NAVIGATION RADIO BUTTON STYLING
    -------------------------------------------------- */

    /* Navigation container */

    div[role="radiogroup"] {
        display: flex;
        flex-wrap: wrap;
        gap: 10px;
        padding: 14px 0;
        align-items: center;
    }

    /* Unselected navigation buttons */

    div[role="radiogroup"] label {
        background-color: #F1F5F2 !important;
        border: 1px solid #C8D8CF !important;
        border-radius: 9px !important;
        padding: 11px 18px !important;
        cursor: pointer;
        transition: all 0.22s ease-in-out;
    }

    /* Inactive button text visibility */

    div[role="radiogroup"] label,
    div[role="radiogroup"] label p,
    div[role="radiogroup"] label span,
    div[role="radiogroup"] label div {
        color: #183B35 !important;
        -webkit-text-fill-color: #183B35 !important;
        font-weight: 600 !important;
        opacity: 1 !important;
    }

    /* Hover effect */

    div[role="radiogroup"] label:hover {
        background-color: #DCEBE3 !important;
        border-color: #47766B !important;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(24, 59, 53, 0.12);
    }

    /* Selected navigation button */

    div[role="radiogroup"] label:has(input:checked) {
        background-color: #183B35 !important;
        border: 1px solid #183B35 !important;
        box-shadow: 0 4px 12px rgba(24, 59, 53, 0.20);
    }

    /* Selected button text */

    div[role="radiogroup"] label:has(input:checked),
    div[role="radiogroup"] label:has(input:checked) p,
    div[role="radiogroup"] label:has(input:checked) span,
    div[role="radiogroup"] label:has(input:checked) div {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        font-weight: 600 !important;
        opacity: 1 !important;
    }

    /* Radio indicator */

    div[role="radiogroup"] input[type="radio"] {
        accent-color: #47766B !important;
        cursor: pointer;
    }

    /* Keyboard focus */

    div[role="radiogroup"] label:focus-within {
        outline: 2px solid #47766B;
        outline-offset: 3px;
    }

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 3. DATA LOADING
# --------------------------------------------------

@st.cache_data
def load_csv(filename):

    path = DATA_DIR / filename

    if not path.exists():
        return pd.DataFrame()

    try:
        return pd.read_csv(path).fillna("")

    except Exception as exc:
        st.error(f"Could not read {filename}: {exc}")
        return pd.DataFrame()


services = load_csv("services.csv")
benefits = load_csv("benefits.csv")
referrals = load_csv("referrals.csv")
facilities = load_csv("facilities.csv")
journey = load_csv("patient_journey.csv")
indicators = load_csv("state_indicators.csv")
sources = load_csv("sources.csv")
tests = load_csv("test_scenarios.csv")


# --------------------------------------------------
# 4. SOURCE DISPLAY FUNCTIONS
# --------------------------------------------------

def show_source(source_id):

    if not source_id or sources.empty:
        return

    ids = [
        x.strip()
        for x in str(source_id).split(";")
        if x.strip()
    ]

    if "source_id" not in sources.columns:
        return

    matches = sources[
        sources["source_id"].astype(str).isin(ids)
    ]

    for _, row in matches.iterrows():

        st.markdown(
            f"- [{row['title']}]({row['url']}) — {row['publisher']}"
        )


def source_column(df):

    if df.empty or "source_id" not in df.columns:
        return

    st.markdown("**Sources**")

    all_ids = ";".join(
        df["source_id"].astype(str)
    )

    unique_ids = sorted(
        set(
            x.strip()
            for x in all_ids.split(";")
            if x.strip()
        )
    )

    for sid in unique_ids:
        show_source(sid)


# --------------------------------------------------
# 5. APPLICATION HEADER
# --------------------------------------------------

st.title("UHC Access Improvement")

st.markdown(
    """
    <p class="intro">
    Maternal and newborn healthcare navigation |
    Karnataka case study with selected comparisons
    to Kerala and Tamil Nadu
    </p>
    """,
    unsafe_allow_html=True
)

st.markdown("---")


# --------------------------------------------------
# 6. NAVIGATION
# --------------------------------------------------

pages = [
    "Overview",
    "Find Services",
    "Patient Journey",
    "Referral Guidance",
    "Benefits",
    "State Comparison",
    "Sources"
]

page = st.radio(
    "Navigate",
    pages,
    horizontal=True,
    label_visibility="collapsed"
)

st.markdown("---")


# ==================================================
# PAGE 1: OVERVIEW
# ==================================================

if page == "Overview":

    st.markdown(
        '<p class="section-label">Project overview</p>',
        unsafe_allow_html=True
    )

    st.header(
        "Improving access across the maternal care pathway"
    )

    st.write(
        """
        This prototype brings together service information,
        referral-navigation guidance, government benefit
        summaries and official research sources.

        It is designed to help users understand the services
        available at different stages of maternal and newborn
        healthcare.
        """
    )

    # Project statistics

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Service records",
        len(services)
    )

    c2.metric(
        "Benefit records",
        len(benefits)
    )

    c3.metric(
        "Research sources",
        len(sources)
    )

    st.subheader("Care pathway")

    if not journey.empty:

        for _, item in journey.iterrows():

            with st.expander(
                f"{item['stage_id']} · {item['stage_name']}"
            ):

                st.write(
                    item["expected_services"]
                )

                st.caption(
                    "Access questions: "
                    + str(
                        item["possible_access_gaps_to_investigate"]
                    )
                )

                st.caption(
                    "Next contact: "
                    + str(item["next_contact_point"])
                )

                show_source(
                    item["source_id"]
                )

    else:

        st.info(
            "No patient journey records found."
        )

    st.markdown(
        """
        <div class="notice">
        This tool provides general service-navigation
        information only. It does not diagnose, assess
        symptoms, determine clinical urgency or replace
        advice from a qualified health professional.
        For an emergency, contact local emergency services
        or go to an appropriate emergency facility.
        </div>
        """,
        unsafe_allow_html=True
    )


# ==================================================
# PAGE 2: FIND SERVICES
# ==================================================

elif page == "Find Services":

    st.header(
        "Find maternal and newborn services"
    )

    if services.empty:

        st.warning(
            "services.csv is missing or empty. "
            "Add it to the data folder."
        )

    else:

        f1, f2 = st.columns(2)

        state_options = (
            ["All states"]
            + sorted(
                services["state"]
                .astype(str)
                .unique()
                .tolist()
            )
        )

        state = f1.selectbox(
            "State",
            state_options
        )

        query = f2.text_input(
            "Search services",
            placeholder="e.g. antenatal, pregnancy registration, postnatal"
        )

        view = services.copy()

        if state != "All states":

            view = view[
                view["state"] == state
            ]

        if query.strip():

            searchable = view.astype(str).agg(
                " ".join,
                axis=1
            )

            view = view[
                searchable.str.contains(
                    query.strip(),
                    case=False,
                    na=False
                )
            ]

        st.caption(
            f"{len(view)} service record(s)"
        )

        if view.empty:

            st.info(
                "No matching services found. "
                "Try another search term or state."
            )

        for _, item in view.iterrows():

            with st.expander(
                f"{item['service_name']} · {item['state']}"
            ):

                st.write(
                    item["description"]
                )

                st.write(
                    "**Where:** "
                    + str(item["level_or_setting"])
                )

                st.write(
                    "**How to navigate:** "
                    + str(item["how_to_navigate"])
                )

                st.write(
                    "**Intended user:** "
                    + str(item["intended_user"])
                )

                st.caption(
                    item["verification_note"]
                )

                show_source(
                    item["source_id"]
                )


# ==================================================
# PAGE 3: PATIENT JOURNEY
# ==================================================

elif page == "Patient Journey":

    st.header(
        "Patient journey map"
    )

    st.write(
        """
        A simplified pathway showing typical service contacts.
        Actual care plans must be determined by qualified
        health professionals.
        """
    )

    if not journey.empty:

        for i, item in journey.iterrows():

            st.markdown(
                f"### {i + 1}. {item['stage_name']}"
            )

            a, b = st.columns(2)

            with a:

                st.write(
                    "**Expected services**"
                )

                st.write(
                    item["expected_services"]
                )

                st.write(
                    "**People involved**"
                )

                st.write(
                    item["people_involved"]
                )

            with b:

                st.write(
                    "**Access gaps to investigate**"
                )

                st.write(
                    item["possible_access_gaps_to_investigate"]
                )

                st.write(
                    "**Next contact point**"
                )

                st.write(
                    item["next_contact_point"]
                )

            with st.expander(
                "Evidence and notes"
            ):

                st.caption(
                    item["notes"]
                )

                show_source(
                    item["source_id"]
                )

            if i < len(journey) - 1:

                st.markdown(
                    """
                    <div style="
                        text-align:center;
                        color:#6A8A7F;
                        font-size:22px;
                    ">↓</div>
                    """,
                    unsafe_allow_html=True
                )

    else:

        st.warning(
            "patient_journey.csv is missing or empty."
        )


# ==================================================
# PAGE 4: REFERRAL GUIDANCE
# ==================================================

elif page == "Referral Guidance":

    st.header(
        "Referral navigation"
    )

    st.markdown(
        """
        <div class="notice">
        Referral examples are for understanding
        administrative handoffs only. A clinician must
        decide whether a referral is needed, its urgency
        and the appropriate destination. Do not delay
        emergency care to use this tool.
        </div>
        """,
        unsafe_allow_html=True
    )

    if referrals.empty:

        st.warning(
            "referrals.csv is missing or empty."
        )

    else:

        for _, item in referrals.iterrows():

            with st.expander(
                f"{item['from_level']} → "
                f"{item['to_level_or_facility']}"
            ):

                st.write(
                    "**Reason / trigger:** "
                    + str(item["trigger_or_reason"])
                )

                st.write(
                    "**Process:** "
                    + str(item["process_summary"])
                )

                st.write(
                    "**Navigation checklist:** "
                    + str(item["navigation_checklist"])
                )

                st.caption(
                    item["safety_and_scope_note"]
                )

                show_source(
                    item["source_id"]
                )


# ==================================================
# PAGE 5: BENEFITS
# ==================================================

elif page == "Benefits":

    st.header(
        "Government benefits and entitlements"
    )

    st.write(
        """
        The entries below summarise programme information.
        Eligibility, documents, payment values and local
        availability must be confirmed through current
        official guidance.
        """
    )

    if benefits.empty:

        st.warning(
            "benefits.csv is missing or empty."
        )

    else:

        state = st.selectbox(
            "Filter by state",
            [
                "All states",
                "Karnataka",
                "Kerala",
                "Tamil Nadu"
            ]
        )

        view = benefits.copy()

        if state != "All states":

            view = view[
                view["state_coverage"]
                .astype(str)
                .str.contains(
                    state,
                    case=False,
                    na=False
                )
            ]

        if view.empty:

            st.info(
                "No benefit records found for this state."
            )

        for _, item in view.iterrows():

            with st.expander(
                f"{item['scheme_name']} · "
                f"{item['state_coverage']}"
            ):

                st.write(
                    "**Eligibility summary:** "
                    + str(item["eligibility_summary"])
                )

                st.write(
                    "**Covered services / benefits:** "
                    + str(item["covered_services_or_benefits"])
                )

                st.write(
                    "**Cash amount / value:** "
                    + str(item["cash_amount_or_value"])
                )

                st.write(
                    "**How to access:** "
                    + str(item["how_to_claim_or_access"])
                )

                st.caption(
                    item["verification_note"]
                )

                show_source(
                    item["source_id"]
                )


# ==================================================
# PAGE 6: STATE COMPARISON
# ==================================================

elif page == "State Comparison":

    st.header(
        "Karnataka, Kerala and Tamil Nadu"
    )

    st.write(
        """
        Compare selected survey indicators.
        Values are shown only where a source-backed
        record is present.
        """
    )

    if indicators.empty:

        st.warning(
            "state_indicators.csv is missing or empty."
        )

    else:

        round_options = sorted(
            indicators["survey_round"]
            .astype(str)
            .unique()
            .tolist()
        )

        round_choice = st.selectbox(
            "Survey round",
            round_options
        )

        metric_options = sorted(
            indicators[
                indicators["survey_round"] == round_choice
            ]["indicator"]
            .astype(str)
            .unique()
            .tolist()
        )

        if metric_options:

            metric = st.selectbox(
                "Indicator",
                metric_options
            )

            view = indicators[
                (indicators["survey_round"] == round_choice)
                & (indicators["indicator"] == metric)
            ].copy()

            if not view.empty:

                view["value"] = pd.to_numeric(
                    view["value"],
                    errors="coerce"
                )

                chart_data = view.dropna(
                    subset=["value"]
                )

                if not chart_data.empty:

                    fig = px.bar(
                        chart_data,
                        x="state",
                        y="value",
                        text="value",
                        title=f"{metric} – {round_choice}",
                        labels={
                            "value": "Percent",
                            "state": "State"
                        }
                    )

                    fig.update_traces(
                        texttemplate="%{text:.1f}%",
                        textposition="outside"
                    )

                    fig.update_layout(
                        yaxis_range=[0, 110],
                        showlegend=False,
                        margin=dict(
                            t=55,
                            b=15,
                            l=10,
                            r=10
                        )
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

                else:

                    st.info(
                        "No numeric values are available "
                        "for this indicator."
                    )

                display_columns = [
                    "state",
                    "survey_period",
                    "indicator",
                    "value",
                    "definition_or_note",
                    "source_id"
                ]

                available_columns = [
                    col for col in display_columns
                    if col in view.columns
                ]

                st.dataframe(
                    view[available_columns],
                    use_container_width=True,
                    hide_index=True
                )

                st.caption(
                    """
                    Do not interpret this chart as a ranking
                    of health-system quality. Survey periods
                    and indicator definitions must be checked.
                    """
                )

                source_column(view)

            else:

                st.info(
                    "No source-backed values are currently "
                    "entered for this combination. Missing "
                    "values are left blank rather than estimated."
                )

        else:

            st.info(
                "No indicators are available for this survey round."
            )


# ==================================================
# PAGE 7: SOURCES
# ==================================================

elif page == "Sources":

    st.header(
        "Research sources"
    )

    st.write(
        """
        Official and institutional references used
        to prepare the starter dataset.
        """
    )

    if sources.empty:

        st.warning(
            "sources.csv is missing or empty."
        )

    else:

        for _, item in sources.iterrows():

            with st.container(border=True):

                st.markdown(
                    f"**{item['title']}**"
                )

                st.caption(
                    str(item["publisher"])
                    + " · "
                    + str(item["date_or_period"])
                )

                st.write(
                    item["relevance"]
                )

                st.markdown(
                    f"[Open official source]({item['url']})"
                )

                st.caption(
                    "Research note: "
                    + str(item["caveat"])
                )


# --------------------------------------------------
# 8. FOOTER
# --------------------------------------------------

st.markdown("---")

st.caption(
    """
    UHC Access-Improvement Prototype ·
    Research and demonstration tool ·
    Verify current local services and entitlements
    before relying on them.
    """
)
