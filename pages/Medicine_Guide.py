# ==========================================================
# MediMind AI
# Medicine_Guide.py
# Part 1
# ==========================================================

import streamlit as st
import pandas as pd

from utils.ui import load_css, footer
from utils.session import init_session, is_logged_in

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Medicine Guide | MediMind AI",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_css()
init_session()

# ==========================================================
# LOGIN VALIDATION
# ==========================================================

if not is_logged_in():

    st.warning(
        "🔒 Please login to access the Medicine Guide."
    )

    st.switch_page("pages/Login.py")

# ==========================================================
# LOAD MEDICINE DATABASE
# ==========================================================

@st.cache_data(show_spinner=False)
def load_medicine_database():

    try:

        data = pd.read_csv("data/medicines.csv")

        # Clean column names
        data.columns = (
            data.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
        )

        # Rename common column names
        rename_columns = {
            "medicine_name": "name",
            "drug_name": "name",
            "medicine": "name",
            "medicine_type": "type",
            "side_effect": "side_effects",
            "side_effect": "side_effects"
        }

        data.rename(columns=rename_columns, inplace=True)

        # Required columns
        required = [
            "name",
            "category",
            "type",
            "manufacturer",
            "uses",
            "dosage",
            "precautions",
            "side_effects",
            "interactions"
        ]

        # Create missing columns
        for col in required:

            if col not in data.columns:
                data[col] = ""

        data.fillna("", inplace=True)

        return data

    except Exception as e:

        st.error(f"Medicine database could not be loaded.\n\n{e}")

        return pd.DataFrame()


medicine_data = load_medicine_database()

# ==========================================================
# DATABASE VALIDATION
# ==========================================================

if medicine_data.empty:

    st.error("❌ No medicine database found.")

    st.info(
        "Place medicines.csv inside the data folder."
    )

    st.stop()

# ==========================================================
# HEADER
# ==========================================================

st.title("💊 MediMind AI Medicine Guide")

st.caption(
    "AI-Powered Medicine Information & Safety Assistant"
)

st.write(
"""
Search medicines, explore their medical information,
general dosage guidelines, precautions,
side effects and safety recommendations.

⚠️ Information provided is for educational purposes only.
"""
)

st.divider()

# ==========================================================
# DASHBOARD METRICS
# ==========================================================

metric1, metric2, metric3, metric4 = st.columns(4)

with metric1:

    st.metric(
        "Medicines",
        len(medicine_data)
    )

with metric2:

    st.metric(
        "Categories",
        medicine_data["category"].nunique()
    )

with metric3:

    st.metric(
        "Manufacturers",
        medicine_data["manufacturer"].replace("", pd.NA).dropna().nunique()
    )

with metric4:

    st.metric(
        "Database Status",
        "Online"
    )

st.divider()

# ==========================================================
# SEARCH PANEL
# ==========================================================

st.subheader("🔍 Search Medicine")

left, right = st.columns([3,1])

with left:

    search = st.text_input(
        "Medicine Name",
        placeholder="Search medicine..."
    )

with right:

    categories = ["All"] + sorted(

        medicine_data["category"]
        .replace("", pd.NA)
        .dropna()
        .unique()
        .tolist()

    )

    selected_category = st.selectbox(
        "Category",
        categories
    )

st.divider()
# ==========================================================
# SEARCH RESULTS
# ==========================================================

filtered_data = medicine_data.copy()

# Filter by category
if selected_category != "All":
    filtered_data = filtered_data[
        filtered_data["category"].str.lower() ==
        selected_category.lower()
    ]

# Search by medicine name
if search:

    filtered_data = filtered_data[
        filtered_data["name"]
        .astype(str)
        .str.contains(
            search,
            case=False,
            na=False
        )
    ]


# ==========================================================
# RESULT HEADER
# ==========================================================

st.subheader("📋 Search Results")

if search:

    st.success(
        f"Found {len(filtered_data)} medicine(s)"
    )

else:

    st.info(
        f"Showing all {len(filtered_data)} medicines"
    )


# ==========================================================
# NO RESULT
# ==========================================================

if filtered_data.empty:

    st.warning(
        """
        No medicine found.

        Try another medicine name
        or choose another category.
        """
    )

else:

    # ======================================================
    # MEDICINE CARDS
    # ======================================================

    for _, medicine in filtered_data.iterrows():

        with st.container(border=True):

            st.subheader(
                f"💊 {medicine['name']}"
            )

            info1, info2, info3 = st.columns(3)

            with info1:

                st.metric(
                    "Category",
                    medicine.get(
                        "category",
                        "General"
                    )
                )

            with info2:

                st.metric(
                    "Type",
                    medicine.get(
                        "type",
                        "Medicine"
                    )
                )

            with info3:

                st.metric(
                    "Manufacturer",
                    medicine.get(
                        "manufacturer",
                        "N/A"
                    )
                )

            st.divider()

            # ===============================================
            # TABS
            # ===============================================

            tab1, tab2, tab3, tab4 = st.tabs([

                "🩺 Uses",

                "💊 Dosage",

                "⚠️ Safety",

                "📄 Details"

            ])

            # -----------------------------------------------

            with tab1:

                st.success(
                    medicine.get(
                        "uses",
                        "Information not available."
                    )
                )

            # -----------------------------------------------

            with tab2:

                st.info(
                    medicine.get(
                        "dosage",
                        "Consult healthcare professional."
                    )
                )

            # -----------------------------------------------

            with tab3:

                st.warning(
                    medicine.get(
                        "precautions",
                        "Consult your doctor before use."
                    )
                )

                st.error(
                    medicine.get(
                        "side_effects",
                        "No side effects available."
                    )
                )

            # -----------------------------------------------

            with tab4:

                st.markdown(
                    "### Drug Interactions"
                )

                st.write(
                    medicine.get(
                        "interactions",
                        "No interaction information available."
                    )
                )

                st.markdown(
                    "### Storage"
                )

                st.write(
                    medicine.get(
                        "storage",
                        "Store in a cool and dry place."
                    )
                )

                st.markdown(
                    "### Pregnancy"
                )

                st.write(
                    medicine.get(
                        "pregnancy",
                        "Consult doctor."
                    )
                )

                st.markdown(
                    "### Breastfeeding"
                )

                st.write(
                    medicine.get(
                        "breastfeeding",
                        "Consult doctor."
                    )
                )

                st.markdown(
                    "### Alcohol"
                )

                st.write(
                    medicine.get(
                        "alcohol",
                        "Avoid alcohol unless advised."
                    )
                )

                st.markdown(
                    "### Driving"
                )

                st.write(
                    medicine.get(
                        "driving",
                        "May affect driving ability."
                    )
                )

            st.divider()

            # ===============================================
            # SAFETY REMINDER
            # ===============================================

            st.info(
                """
                ⚠️ Always follow your doctor's prescription.
                Never self-medicate or exceed the recommended dosage.
                """
            )
            # ==========================================================
# AI MEDICINE SAFETY ASSISTANT
# ==========================================================

st.divider()

st.subheader("🤖 AI Medicine Safety Assistant")

st.write(
    """
Ask a medicine-related question to receive
general educational guidance.

⚠️ This assistant does not prescribe medicines
or replace a licensed healthcare professional.
"""
)

question = st.text_area(
    "Ask your question",
    placeholder="Example: Can I take Paracetamol after food?"
)

if st.button(
    "💬 Ask AI",
    use_container_width=True
):

    if question.strip():

        with st.spinner("Analyzing your question..."):

            answer = f"""
### AI Response

**Your Question**

{question}

### General Guidance

• Always follow the dosage recommended by your doctor.

• Read the medicine label before use.

• Never take more than the recommended dose.

• Inform your doctor about:
  - Allergies
  - Existing diseases
  - Pregnancy
  - Breastfeeding
  - Current medications

• If severe side effects occur,
seek immediate medical attention.

⚠️ MediMind AI provides educational information only.
It cannot diagnose diseases or prescribe medicines.
"""

            st.success(answer)

    else:

        st.warning(
            "Please enter your question."
        )

# ==========================================================
# QUICK HEALTH TIPS
# ==========================================================

st.divider()

st.subheader("💡 Medicine Safety Tips")

tip1, tip2 = st.columns(2)

with tip1:

    st.info("""
### ✅ Safe Medicine Practices

• Always complete the prescribed course.

• Store medicines correctly.

• Check expiry dates.

• Keep medicines away from children.

• Avoid sharing medicines.
""")

with tip2:

    st.warning("""
### ⚠️ Avoid

• Self-medication

• Overdose

• Mixing medicines without advice

• Alcohol with incompatible medicines

• Ignoring allergic reactions
""")

# ==========================================================
# POPULAR CATEGORIES
# ==========================================================

st.divider()

st.subheader("📚 Popular Medicine Categories")

categories = [

    "💊 Pain Relief",
    "🤒 Fever & Cold",
    "🦠 Antibiotics",
    "❤️ Heart Care",
    "🩸 Diabetes",
    "🌿 Vitamins",
    "🧠 Neurology",
    "🦴 Bone Health",
    "👁 Eye Care"

]

cols = st.columns(3)

for index, category in enumerate(categories):

    with cols[index % 3]:

        st.button(
            category,
            use_container_width=True
        )

# ==========================================================
# DATABASE SUMMARY
# ==========================================================

st.divider()

st.subheader("📊 Database Overview")

summary1, summary2, summary3 = st.columns(3)

with summary1:

    st.metric(
        "Medicines",
        len(medicine_data)
    )

with summary2:

    st.metric(
        "Categories",
        medicine_data["category"].replace("", pd.NA).dropna().nunique()
    )

with summary3:

    st.metric(
        "Database Status",
        "Healthy ✅"
    )

# ==========================================================
# DISCLAIMER
# ==========================================================

st.divider()

st.warning(
"""
## ⚠️ Medical Disclaimer

MediMind AI provides medicine information for educational
purposes only.

The platform:

• Does NOT diagnose diseases.

• Does NOT prescribe medicines.

• Does NOT replace qualified healthcare professionals.

Always consult a licensed doctor or pharmacist before
starting, stopping or changing any medication.

If you experience severe symptoms,
visit the nearest healthcare facility immediately.
"""
)

# ==========================================================
# FOOTER
# ==========================================================

footer()
