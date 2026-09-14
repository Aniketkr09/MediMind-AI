from pathlib import Path

import pandas as pd
import streamlit as st

from utils.ui import load_css, footer
from utils.session import init_session, is_logged_in


st.set_page_config(
    page_title="Medicine Intelligence | MediMind AI",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="expanded",
)

load_css()
init_session()


if not is_logged_in():
    st.warning("🔒 Please log in to access MediMind AI Medicine Intelligence.")
    if st.button("Go to Login", type="primary", use_container_width=True):
        st.switch_page("pages/Login.py")
    st.stop()


BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "data" / "medicines.csv"


REQUIRED_COLUMNS = [
    "name",
    "category",
    "type",
    "manufacturer",
    "uses",
    "dosage",
    "precautions",
    "side_effects",
    "interactions",
    "storage",
    "pregnancy",
    "breastfeeding",
    "alcohol",
    "driving",
]


@st.cache_data(show_spinner=False)
def load_medicine_database():
    if not DATABASE_PATH.exists():
        return pd.DataFrame()

    try:
        data = pd.read_csv(DATABASE_PATH, encoding="utf-8")

        data.columns = (
            data.columns
            .astype(str)
            .str.strip()
            .str.lower()
            .str.replace(" ", "_", regex=False)
        )

        rename_columns = {
            "medicine_name": "name",
            "drug_name": "name",
            "medicine": "name",
            "medicine_type": "type",
            "side_effect": "side_effects",
        }

        data.rename(columns=rename_columns, inplace=True)

        for column in REQUIRED_COLUMNS:
            if column not in data.columns:
                data[column] = ""

        data = data[REQUIRED_COLUMNS].copy()

        for column in REQUIRED_COLUMNS:
            data[column] = data[column].fillna("").astype(str).str.strip()

        data = data[data["name"] != ""].copy()
        data = data.drop_duplicates(subset=["name"], keep="first")
        data.reset_index(drop=True, inplace=True)

        return data

    except Exception:
        return pd.DataFrame()


medicine_data = load_medicine_database()


if medicine_data.empty:
    st.error("❌ Medicine database could not be loaded.")
    st.info(
        f"Make sure the file exists at: {DATABASE_PATH}"
    )
    st.stop()


st.markdown(
    """
    <style>
    .mm-hero {
        padding: 2rem 2.2rem;
        border-radius: 24px;
        margin-bottom: 1.5rem;
        border: 1px solid rgba(128,128,128,0.22);
        background: linear-gradient(
            135deg,
            rgba(76,175,80,0.12),
            rgba(33,150,243,0.10)
        );
    }

    .mm-hero-title {
        font-size: 2.45rem;
        font-weight: 800;
        margin-bottom: 0.35rem;
    }

    .mm-hero-text {
        font-size: 1.05rem;
        opacity: 0.78;
        line-height: 1.6;
    }

    .medicine-title {
        font-size: 1.55rem;
        font-weight: 750;
        margin-bottom: 0.2rem;
    }

    .medicine-subtitle {
        opacity: 0.7;
        margin-bottom: 1rem;
    }

    .section-label {
        font-size: 0.78rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        opacity: 0.62;
        margin-bottom: 0.25rem;
    }

    .ai-box {
        padding: 1.3rem;
        border-radius: 18px;
        border: 1px solid rgba(128,128,128,0.2);
        background: rgba(128,128,128,0.06);
    }

    .disclaimer {
        padding: 1.2rem;
        border-radius: 18px;
        border: 1px solid rgba(255,170,0,0.35);
        background: rgba(255,170,0,0.08);
    }
    </style>
    """,
    unsafe_allow_html=True,
)


st.markdown(
    """
    <div class="mm-hero">
        <div class="mm-hero-title">💊 Medicine Intelligence</div>
        <div class="mm-hero-text">
            Explore medicine information, safety considerations,
            dosage guidance, interactions and general educational insights
            through the MediMind AI healthcare platform.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


total_medicines = len(medicine_data)

total_categories = (
    medicine_data["category"]
    .replace("", pd.NA)
    .dropna()
    .nunique()
)

total_manufacturers = (
    medicine_data["manufacturer"]
    .replace("", pd.NA)
    .dropna()
    .nunique()
)


m1, m2, m3, m4 = st.columns(4)

with m1:
    st.metric("💊 Medicines", total_medicines)

with m2:
    st.metric("🗂️ Categories", total_categories)

with m3:
    st.metric("🏭 Manufacturers", total_manufacturers)

with m4:
    st.metric("🟢 Database", "Operational")


st.divider()


st.subheader("🔎 Medicine Discovery")

search_col, category_col, type_col = st.columns([2.5, 1.2, 1.2])


with search_col:
    search_query = st.text_input(
        "Search",
        placeholder="Search medicine, use, category or manufacturer...",
        label_visibility="collapsed",
    )


with category_col:
    category_options = ["All Categories"] + sorted(
        medicine_data.loc[
            medicine_data["category"] != "", "category"
        ].unique().tolist()
    )

    selected_category = st.selectbox(
        "Category",
        category_options,
        label_visibility="collapsed",
    )


with type_col:
    type_options = ["All Types"] + sorted(
        medicine_data.loc[
            medicine_data["type"] != "", "type"
        ].unique().tolist()
    )

    selected_type = st.selectbox(
        "Type",
        type_options,
        label_visibility="collapsed",
    )


filtered_data = medicine_data.copy()


if selected_category != "All Categories":
    filtered_data = filtered_data[
        filtered_data["category"].str.lower()
        == selected_category.lower()
    ]


if selected_type != "All Types":
    filtered_data = filtered_data[
        filtered_data["type"].str.lower()
        == selected_type.lower()
    ]


if search_query.strip():
    query = search_query.strip().lower()

    searchable_columns = [
        "name",
        "category",
        "type",
        "manufacturer",
        "uses",
        "precautions",
    ]

    search_mask = pd.Series(
        False,
        index=filtered_data.index,
    )

    for column in searchable_columns:
        search_mask |= (
            filtered_data[column]
            .str.lower()
            .str.contains(query, na=False, regex=False)
        )

    filtered_data = filtered_data[search_mask]


st.caption(
    f"Showing {len(filtered_data)} of {len(medicine_data)} medicines"
)


if filtered_data.empty:
    st.warning(
        "No medicines matched your search. "
        "Try a different medicine name, category or keyword."
    )
else:

    st.divider()

    for _, medicine in filtered_data.iterrows():

        medicine_name = medicine["name"]
        category = medicine["category"] or "General"
        medicine_type = medicine["type"] or "Medicine"
        manufacturer = medicine["manufacturer"] or "Not specified"

        with st.container(border=True):

            st.markdown(
                f"""
                <div class="medicine-title">
                    💊 {medicine_name}
                </div>
                <div class="medicine-subtitle">
                    {category} · {medicine_type} · {manufacturer}
                </div>
                """,
                unsafe_allow_html=True,
            )

            info1, info2, info3 = st.columns(3)

            with info1:
                st.markdown(
                    '<div class="section-label">Category</div>',
                    unsafe_allow_html=True,
                )
                st.write(category)

            with info2:
                st.markdown(
                    '<div class="section-label">Medicine Type</div>',
                    unsafe_allow_html=True,
                )
                st.write(medicine_type)

            with info3:
                st.markdown(
                    '<div class="section-label">Manufacturer</div>',
                    unsafe_allow_html=True,
                )
                st.write(manufacturer)

            st.divider()

            tab_uses, tab_dosage, tab_safety, tab_details = st.tabs(
                [
                    "🩺 Uses",
                    "💊 Dosage",
                    "🛡️ Safety",
                    "📋 Details",
                ]
            )

            with tab_uses:
                st.markdown("### What is it used for?")
                st.write(
                    medicine["uses"]
                    or "Usage information is not available."
                )

            with tab_dosage:
                st.markdown("### General dosage information")
                st.info(
                    medicine["dosage"]
                    or "Dosage information is not available."
                )

                st.caption(
                    "Dosage must be confirmed with a qualified healthcare professional."
                )

            with tab_safety:

                safety_left, safety_right = st.columns(2)

                with safety_left:
                    st.markdown("### ⚠️ Precautions")
                    st.warning(
                        medicine["precautions"]
                        or "No precaution information is available."
                    )

                    st.markdown("### Possible side effects")
                    st.error(
                        medicine["side_effects"]
                        or "Side-effect information is not available."
                    )

                with safety_right:
                    st.markdown("### 🔄 Drug interactions")
                    st.info(
                        medicine["interactions"]
                        or "Interaction information is not available."
                    )

                    st.markdown("### 🍷 Alcohol")
                    st.write(
                        medicine["alcohol"]
                        or "No alcohol information is available."
                    )

            with tab_details:

                detail_left, detail_right = st.columns(2)

                with detail_left:
                    st.markdown("### 📦 Storage")
                    st.write(
                        medicine["storage"]
                        or "Follow the storage instructions on the package."
                    )

                    st.markdown("### 🤰 Pregnancy")
                    st.write(
                        medicine["pregnancy"]
                        or "Consult a qualified healthcare professional."
                    )

                with detail_right:
                    st.markdown("### 🍼 Breastfeeding")
                    st.write(
                        medicine["breastfeeding"]
                        or "Consult a qualified healthcare professional."
                    )

                    st.markdown("### 🚗 Driving")
                    st.write(
                        medicine["driving"]
                        or "Use caution and check whether the medicine causes drowsiness."
                    )

            st.info(
                "⚠️ Always follow the prescription or instructions "
                "provided by your doctor or pharmacist."
            )


st.divider()


st.markdown(
    """
    <div class="ai-box">
        <h3>🤖 MediMind AI Safety Assistant</h3>
        <p>
            Ask a general medicine-information question. The assistant
            can use the medicine database to provide educational context.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


question = st.text_area(
    "Your question",
    placeholder=(
        "Example: What is Paracetamol generally used for?"
    ),
    height=110,
)


if st.button(
    "✨ Analyze with MediMind AI",
    type="primary",
    use_container_width=True,
):

    if not question.strip():
        st.warning("Please enter a medicine-related question.")
    else:

        query = question.strip().lower()

        matched = medicine_data[
            medicine_data["name"]
            .str.lower()
            .apply(lambda name: name in query)
        ]

        if not matched.empty:

            medicine = matched.iloc[0]

            st.success(
                f"### 💊 {medicine['name']}"
            )

            st.write(
                f"**Category:** {medicine['category'] or 'General'}"
            )

            st.write(
                f"**General use:** "
                f"{medicine['uses'] or 'Information unavailable.'}"
            )

            st.write(
                f"**Dosage information:** "
                f"{medicine['dosage'] or 'Consult a healthcare professional.'}"
            )

            st.write(
                f"**Precautions:** "
                f"{medicine['precautions'] or 'Consult a healthcare professional.'}"
            )

            st.warning(
                "This response is educational information from the "
                "MediMind AI medicine database. It is not a diagnosis "
                "or personalized prescription."
            )

        else:

            st.info(
                "I couldn't identify a specific medicine in your question. "
                "Try including the medicine name, for example: "
                "'What is Paracetamol used for?'"
            )


st.divider()


st.subheader("🧠 Smart Medicine Safety Principles")

tip1, tip2, tip3 = st.columns(3)

with tip1:
    st.markdown("### 🔍 Verify")
    st.write(
        "Check the medicine name, strength, expiry date and instructions "
        "before taking any medication."
    )

with tip2:
    st.markdown("### 🛡️ Protect")
    st.write(
        "Avoid self-medication, unexpected combinations and doses "
        "that differ from professional guidance."
    )

with tip3:
    st.markdown("### 👨‍⚕️ Consult")
    st.write(
        "Ask a doctor or pharmacist when you are unsure about dosage, "
        "interactions, pregnancy, allergies or side effects."
    )


st.divider()


st.markdown(
    """
    <div class="disclaimer">
        <h3>⚠️ Medical Disclaimer</h3>
        <p>
            MediMind AI is an educational healthcare-information platform.
            The information presented here is not intended to diagnose,
            treat, cure or prevent any disease and should not be considered
            a substitute for professional medical advice.
        </p>
        <p>
            Always consult a qualified doctor or pharmacist before starting,
            stopping or changing medication. In an emergency or if severe
            symptoms occur, seek immediate medical care.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


footer()