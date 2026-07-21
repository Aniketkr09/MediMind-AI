import os
import pickle
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score


# =====================================================
# PATH CONFIGURATION
# =====================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)


DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "diseases.csv"
)


MODEL_DIR = os.path.join(
    BASE_DIR,
    "models"
)


MODEL_PATH = os.path.join(
    MODEL_DIR,
    "disease_model.pkl"
)


os.makedirs(
    MODEL_DIR,
    exist_ok=True
)



# =====================================================
# LOAD DATASET
# =====================================================

print("Loading dataset...")


data = pd.read_csv(
    DATA_PATH
)


print(data.head())

print(
    "Dataset shape:",
    data.shape
)



# =====================================================
# CLEAN COLUMN NAMES
# =====================================================

data.columns = (

    data.columns

    .str.strip()

    .str.lower()

)



# Remove empty rows

data.dropna(
    inplace=True
)



# =====================================================
# TARGET COLUMN
# =====================================================

TARGET = "disease"


if TARGET not in data.columns:

    raise Exception(
        "Disease column not found in dataset"
    )



# Features

X = data.drop(
    TARGET,
    axis=1
)


# Labels

y = data[TARGET]



print(
    "Features:",
    list(X.columns)
)



# =====================================================
# ENCODE DISEASE LABELS
# =====================================================

encoder = LabelEncoder()


y_encoded = encoder.fit_transform(
    y
)



# =====================================================
# TRAIN TEST SPLIT
# =====================================================

X_train, X_test, y_train, y_test = train_test_split(

    X,

    y_encoded,

    test_size=0.2,

    random_state=42

)



# =====================================================
# TRAIN MODEL
# =====================================================

print(
    "Training model..."
)


model = RandomForestClassifier(

    n_estimators=200,

    random_state=42

)



model.fit(

    X_train,

    y_train

)



# =====================================================
# MODEL ACCURACY
# =====================================================

prediction = model.predict(
    X_test
)


accuracy = accuracy_score(

    y_test,

    prediction

)


print(

    f"Accuracy: {accuracy*100:.2f}%"

)



# =====================================================
# SAVE MODEL PACKAGE
# =====================================================

model_data = {


    "model":

    model,


    "encoder":

    encoder,


    "features":

    list(X.columns)


}



with open(

    MODEL_PATH,

    "wb"

) as file:


    pickle.dump(

        model_data,

        file

    )



print(
    "================================="
)

print(
    "Model saved successfully"
)

print(
    MODEL_PATH
)

print(
    "================================="
)