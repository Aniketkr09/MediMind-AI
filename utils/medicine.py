"""
==========================================================
MediMind AI
Medicine Utility Module
==========================================================
Handles:
• Medicine Database Loading
• Medicine Search
• Medicine Details
• Category Filtering
• Safety Recommendations
• AI Medicine Response
==========================================================
"""

import os
import pandas as pd

# ==========================================================
# DATABASE CONFIGURATION
# ==========================================================

MEDICINE_DATABASE = "data/medicines.csv"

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
    "driving"
]

COLUMN_ALIASES = {
    "medicine_name": "name",
    "drug_name": "name",
    "medicine": "name",
    "side effects": "side_effects",
    "side_effect": "side_effects",
    "medicine_type": "type"
}

# ==========================================================
# LOAD DATABASE
# ==========================================================

def load_medicine_data():
    """
    Load medicine database safely.
    """

    try:

        if not os.path.exists(MEDICINE_DATABASE):
            return pd.DataFrame()

        df = pd.read_csv(MEDICINE_DATABASE)

        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
        )

        df.rename(columns=COLUMN_ALIASES, inplace=True)

        for column in REQUIRED_COLUMNS:

            if column not in df.columns:
                df[column] = ""

        df.fillna("", inplace=True)

        return df

    except Exception as e:

        print(f"Medicine Database Error : {e}")

        return pd.DataFrame()

# ==========================================================
# SEARCH MEDICINE
# ==========================================================

def search_medicine(query):

    data = load_medicine_data()

    if data.empty:
        return pd.DataFrame()

    query = query.strip().lower()

    result = data[
        data["name"]
        .astype(str)
        .str.lower()
        .str.contains(query, na=False)
    ]

    return result

# ==========================================================
# GET MEDICINE DETAILS
# ==========================================================

def get_medicine_details(name):

    result = search_medicine(name)

    if result.empty:
        return None

    medicine = result.iloc[0]

    return medicine.to_dict()

# ==========================================================
# GET CATEGORY LIST
# ==========================================================

def get_categories():

    data = load_medicine_data()

    if data.empty:
        return []

    return sorted(
        data["category"]
        .replace("", pd.NA)
        .dropna()
        .unique()
        .tolist()
    )

# ==========================================================
# FILTER BY CATEGORY
# ==========================================================

def medicines_by_category(category):

    data = load_medicine_data()

    if data.empty:
        return pd.DataFrame()

    return data[
        data["category"]
        .astype(str)
        .str.lower()
        == category.lower()
    ]

# ==========================================================
# SAFETY DATABASE
# ==========================================================

SAFETY_DATABASE = {

    "paracetamol": [

        "Avoid overdose.",

        "Maximum 4 g/day for adults.",

        "Use carefully in liver disease."

    ],

    "ibuprofen": [

        "Take after food.",

        "Avoid stomach ulcers.",

        "Avoid long-term use."

    ],

    "amoxicillin": [

        "Complete the full course.",

        "Do not stop early.",

        "Avoid unnecessary antibiotic use."

    ],

    "cetirizine": [

        "May cause drowsiness.",

        "Avoid alcohol.",

        "Avoid driving if sleepy."

    ],

    "metformin": [

        "Monitor blood sugar.",

        "Take with meals.",

        "Avoid excess alcohol."

    ]

}

# ==========================================================
# SAFETY CHECK
# ==========================================================

def medicine_safety_check(name):

    name = name.lower()

    for medicine in SAFETY_DATABASE:

        if medicine in name:

            return SAFETY_DATABASE[medicine]

    return [

        "Always consult your healthcare professional.",

        "Read the medicine label carefully.",

        "Never exceed the recommended dosage."

    ]

# ==========================================================
# AI RESPONSE
# ==========================================================

def medicine_ai_response(medicine_name):

    details = get_medicine_details(medicine_name)

    if details is None:

        return {

            "status": "not_found",

            "message": "Medicine not found in database."

        }

    return {

        "status": "success",

        "medicine": details["name"],

        "category": details["category"],

        "type": details["type"],

        "manufacturer": details["manufacturer"],

        "uses": details["uses"],

        "dosage": details["dosage"],

        "precautions": details["precautions"],

        "side_effects": details["side_effects"],

        "interactions": details["interactions"],

        "storage": details["storage"],

        "pregnancy": details["pregnancy"],

        "breastfeeding": details["breastfeeding"],

        "alcohol": details["alcohol"],

        "driving": details["driving"],

        "safety": medicine_safety_check(medicine_name)

    }

# ==========================================================
# DATABASE STATISTICS
# ==========================================================

def medicine_statistics():

    data = load_medicine_data()

    if data.empty:

        return {

            "medicines": 0,

            "categories": 0

        }

    return {

        "medicines": len(data),

        "categories": data["category"].replace("", pd.NA).dropna().nunique()

    }

# ==========================================================
# CHECK DATABASE STATUS
# ==========================================================

def database_available():

    data = load_medicine_data()

    return not data.empty
