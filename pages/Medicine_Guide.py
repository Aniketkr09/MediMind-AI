import streamlit as st
import pandas as pd

from utils.ui import load_css, footer
from utils.session import init_session, is_logged_in


# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="Medicine Guide | MediMind AI",
    page_icon="💊",
    layout="wide"
)


load_css()
init_session()



# =====================================
# LOGIN CHECK
# =====================================

if not is_logged_in():

    st.warning(
        "Please login to access Medicine Guide."
    )

    st.switch_page(
        "pages/Login.py"
    )



# =====================================
# LOAD MEDICINE DATABASE
# =====================================

@st.cache_data
def load_medicines():

    try:

        data = pd.read_csv(
            "data/medicines.csv"
        )

        return data


    except:

        return pd.DataFrame()



medicine_data = load_medicines()



# =====================================
# HEADER
# =====================================

st.title(
    "💊 AI Medicine Guide"
)


st.subheader(
    "Smart medicine information assistant"
)


st.write(
"""
MediMind AI helps you understand medicines,
their uses, precautions, and safety information.

Search medicines to get educational information
before consulting a healthcare professional.
"""
)


st.divider()



# =====================================
# SEARCH SECTION
# =====================================

st.markdown(
"## 🔍 Search Medicine"
)



col1,col2 = st.columns(2)



with col1:

    search = st.text_input(
        "Enter medicine name",
        placeholder="Example: Paracetamol"
    )



with col2:

    category = st.selectbox(
        "Medicine Category",

        [
            "All"
        ]
    )



st.divider()



# =====================================
# MEDICINE RESULT
# =====================================


if search:


    if not medicine_data.empty:


        result = medicine_data[
            medicine_data[
                "name"
            ]
            .str.contains(
                search,
                case=False,
                na=False
            )
        ]



        if not result.empty:


            for _, medicine in result.iterrows():


                st.markdown(
                "## 💊 Medicine Information"
                )


                col1,col2,col3 = st.columns(3)



                with col1:

                    st.metric(
                        "Medicine",
                        medicine["name"]
                    )


                with col2:

                    st.metric(
                        "Category",
                        medicine.get(
                            "category",
                            "General"
                        )
                    )


                with col3:

                    st.metric(
                        "Type",
                        medicine.get(
                            "type",
                            "Medicine"
                        )
                    )



                st.divider()



                st.markdown(
                "### 🩺 Uses"
                )


                st.success(
                    medicine.get(
                        "uses",
                        "Information not available"
                    )
                )



                st.markdown(
                "### ⚠️ Precautions"
                )


                st.warning(
                    medicine.get(
                        "precautions",
                        "Consult doctor before use"
                    )
                )



                st.markdown(
                "### 🤒 Possible Side Effects"
                )


                st.info(
                    medicine.get(
                        "side_effects",
                        "Information not available"
                    )
                )



        else:


            st.error(
                "Medicine not found."
            )


    else:


        st.info(
        """
        Medicine database is not available.
        Add medicines.csv inside data folder.
        """
        )



# =====================================
# AI SAFETY ASSISTANT
# =====================================

st.divider()


st.markdown(
"## 🤖 AI Medicine Safety Assistant"
)



question = st.text_input(
    "Ask about medicine safety",
    placeholder="Can I take medicine with food?"
)



if st.button(
    "Ask AI"
):

    if question:


        st.info(
        """
        AI Response:

        Medicine usage depends on the person's
        health condition, age, allergies and
        doctor's advice.

        Always consult a healthcare professional
        before starting or changing medicines.
        """
        )



# =====================================
# POPULAR CATEGORIES
# =====================================

st.divider()


st.markdown(
"## 📚 Medicine Categories"
)


categories = [

"💊 Pain Relief",
"🤒 Fever & Cold",
"🦠 Infection Care",
"❤️ Heart Health",
"🩸 Diabetes Care",
"🌿 Supplements"

]


cols = st.columns(3)


for col,item in zip(
    cols*2,
    categories
):

    with col:

        st.button(item)



# =====================================
# DISCLAIMER
# =====================================

st.warning(
"""
⚠️ Medical Disclaimer:

MediMind AI provides medicine information
for educational purposes only. It does not
prescribe medicines or replace a doctor.
"""
)



footer()