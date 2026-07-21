import os
import pickle
import pandas as pd


# ==================================================
# MODEL PATH
# ==================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "disease_model.pkl"
)



# ==================================================
# SYMPTOMS
# (Must match diseases.csv columns)
# ==================================================

SYMPTOMS = [

    "fever",

    "cough",

    "headache",

    "fatigue",

    "sore_throat",

    "body_pain",

    "nausea",

    "runny_nose",

    "breathing_problem"

]



# ==================================================
# LOAD MODEL
# ==================================================

def load_disease_model():

    try:

        if not os.path.exists(MODEL_PATH):

            print("Model file not found")

            return None


        with open(
            MODEL_PATH,
            "rb"
        ) as file:

            model_package = pickle.load(file)


        return model_package



    except Exception as e:

        print(
            "Model loading error:",
            e
        )

        return None




# ==================================================
# CREATE INPUT DATA
# ==================================================

def prepare_symptom_input(
        selected_symptoms,
        features
):


    values = []


    for feature in features:


        if feature in selected_symptoms:

            values.append(1)

        else:

            values.append(0)



    return pd.DataFrame(

        [values],

        columns=features

    )





# ==================================================
# DISEASE PREDICTION
# ==================================================

def predict_disease(
        selected_symptoms
):


    package = load_disease_model()



    if package is None:

        return {

            "status": "error",

            "disease": "Model unavailable",

            "confidence": 0

        }



    try:


        model = package["model"]

        encoder = package["encoder"]

        features = package["features"]



        input_data = prepare_symptom_input(

            selected_symptoms,

            features

        )



        prediction = model.predict(
            input_data
        )[0]



        disease = encoder.inverse_transform(

            [prediction]

        )[0]



        confidence = 0



        if hasattr(
            model,
            "predict_proba"
        ):


            probability = model.predict_proba(

                input_data

            )


            confidence = round(

                max(probability[0]) * 100,

                2

            )


        else:

            confidence = 75



        return {


            "status": "success",


            "disease": disease,


            "confidence": confidence,


            "symptoms": selected_symptoms


        }



    except Exception as e:


        return {


            "status": "error",


            "disease": "Prediction Error",


            "confidence": 0,


            "error": str(e)

        }





# ==================================================
# RISK ANALYSIS
# ==================================================

def calculate_risk(
        confidence
):


    if confidence >= 85:

        return "High Risk"


    elif confidence >= 60:

        return "Moderate Risk"


    else:

        return "Low Risk"





# ==================================================
# RECOMMENDATIONS
# ==================================================

def get_recommendations(
        disease
):


    recommendations = {


        "Flu":

        [

            "Take proper rest",

            "Drink enough water",

            "Maintain hygiene"

        ],



        "Common Cold":

        [

            "Stay hydrated",

            "Take enough sleep",

            "Avoid cold exposure"

        ],



        "COVID-19":

        [

            "Monitor symptoms",

            "Maintain isolation if required",

            "Consult healthcare professional"

        ],



        "Malaria":

        [

            "Drink fluids",

            "Monitor fever",

            "Seek medical advice"

        ]

    }



    return recommendations.get(

        disease,

        [

            "Maintain healthy lifestyle",

            "Eat balanced food",

            "Consult a doctor"

        ]

    )