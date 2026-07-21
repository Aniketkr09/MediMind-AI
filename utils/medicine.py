import pandas as pd
import os


# ==========================================
# MEDICINE DATABASE PATH
# ==========================================

MEDICINE_PATH = "data/medicines.csv"



# ==========================================
# LOAD MEDICINE DATA
# ==========================================

def load_medicine_data():

    try:

        if os.path.exists(MEDICINE_PATH):

            data = pd.read_csv(
                MEDICINE_PATH
            )

            return data


        return pd.DataFrame()


    except Exception as e:

        print(
            "Medicine database error:",
            e
        )

        return pd.DataFrame()



# ==========================================
# SEARCH MEDICINE
# ==========================================

def search_medicine(
        medicine_name
):

    data = load_medicine_data()


    if data.empty:

        return pd.DataFrame()



    result = data[
        data["name"]
        .str.contains(
            medicine_name,
            case=False,
            na=False
        )
    ]


    return result



# ==========================================
# GET MEDICINE DETAILS
# ==========================================

def get_medicine_details(
        medicine_name
):


    result = search_medicine(
        medicine_name
    )


    if result.empty:

        return None



    medicine = result.iloc[0]



    return {

        "name":
        medicine.get(
            "name",
            "Unknown"
        ),


        "category":
        medicine.get(
            "category",
            "General"
        ),


        "type":
        medicine.get(
            "type",
            "Medicine"
        ),


        "uses":
        medicine.get(
            "uses",
            "Information unavailable"
        ),


        "precautions":
        medicine.get(
            "precautions",
            "Consult doctor before use"
        ),


        "side_effects":
        medicine.get(
            "side_effects",
            "Information unavailable"
        )

    }




# ==========================================
# CATEGORY FILTER
# ==========================================

def get_categories():

    data = load_medicine_data()


    if data.empty:

        return []


    if "category" in data.columns:

        return list(
            data["category"]
            .dropna()
            .unique()
        )


    return []




# ==========================================
# MEDICINES BY CATEGORY
# ==========================================

def medicines_by_category(
        category
):


    data = load_medicine_data()


    if data.empty:

        return pd.DataFrame()



    result = data[
        data["category"]
        .str.contains(
            category,
            case=False,
            na=False
        )
    ]


    return result




# ==========================================
# SAFETY CHECK
# ==========================================

def medicine_safety_check(
        medicine_name
):


    warnings = {


        "Paracetamol":
        [
            "Avoid overdose",
            "Check liver condition",
            "Follow recommended dosage"
        ],



        "Ibuprofen":
        [
            "Avoid if stomach ulcer exists",
            "Take after food",
            "Consult doctor for long use"
        ],



        "Metformin":
        [
            "Use under medical guidance",
            "Monitor blood sugar"
        ]

    }



    for medicine in warnings:


        if medicine.lower() in medicine_name.lower():

            return warnings[medicine]



    return [

        "Consult healthcare professional",

        "Check allergies before use",

        "Follow doctor's advice"

    ]




# ==========================================
# AI MEDICINE RESPONSE
# ==========================================

def medicine_ai_response(
        medicine_name
):


    details = get_medicine_details(
        medicine_name
    )


    if details is None:


        return {

            "status":
            "not_found",


            "message":
            "Medicine information not available"

        }



    return {

        "status":
        "success",


        "medicine":
        details["name"],


        "uses":
        details["uses"],


        "precautions":
        details["precautions"],


        "side_effects":
        details["side_effects"],


        "safety":
        medicine_safety_check(
            medicine_name
        )

    }