from pathlib import Path
from functools import lru_cache
from typing import Any, Dict, List, Optional

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
MEDICINE_DATABASE = BASE_DIR / "data" / "medicines.csv"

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

COLUMN_ALIASES = {
    "medicine_name": "name",
    "drug_name": "name",
    "medicine": "name",
    "medicine_type": "type",
    "side_effect": "side_effects",
    "side_effects": "side_effects",
}

DEFAULT_VALUE = "Information not available."

DEFAULT_SAFETY_GUIDANCE = [
    "Follow the dosage instructions provided by a qualified healthcare professional.",
    "Read the medicine label and patient information carefully.",
    "Do not exceed the recommended dose.",
    "Check for allergies and possible drug interactions.",
    "Ask a doctor or pharmacist if you are unsure about a medicine.",
]

SAFETY_DATABASE = {
    "paracetamol": [
        "Do not exceed the recommended dose.",
        "Check other medicines for additional paracetamol or acetaminophen.",
        "Use medical guidance if you have liver disease.",
        "Avoid excessive alcohol consumption.",
    ],
    "ibuprofen": [
        "Take only as directed and preferably with food if advised.",
        "Use caution with stomach ulcers or kidney problems.",
        "Do not combine with other NSAIDs unless advised.",
        "Ask a healthcare professional about long-term use.",
    ],
    "amoxicillin": [
        "Use only when prescribed for an appropriate bacterial infection.",
        "Complete the prescribed course unless your clinician advises otherwise.",
        "Tell your healthcare professional about penicillin allergies.",
        "Do not use leftover antibiotics for future illnesses.",
    ],
    "cetirizine": [
        "May cause drowsiness in some people.",
        "Avoid alcohol if it increases drowsiness.",
        "Use caution when driving until you know how it affects you.",
        "Follow the recommended dose.",
    ],
    "metformin": [
        "Take according to the prescribed schedule.",
        "Taking it with meals may reduce stomach-related side effects.",
        "Kidney function may need monitoring.",
        "Discuss alcohol consumption with your healthcare professional.",
    ],
    "azithromycin": [
        "Use only as prescribed for an appropriate infection.",
        "Complete the prescribed course unless advised otherwise.",
        "Tell your doctor about heart rhythm problems or relevant medicines.",
        "Check potential interactions with other medicines.",
    ],
    "omeprazole": [
        "Use according to professional or product guidance.",
        "Avoid unnecessary prolonged use without medical advice.",
        "Tell your healthcare professional about other medicines you take.",
    ],
    "amlodipine": [
        "Monitor blood pressure as recommended.",
        "Take the medicine consistently according to the prescription.",
        "Dizziness may occur in some people.",
        "Do not change the dose without professional advice.",
    ],
    "atorvastatin": [
        "Take according to the prescribed schedule.",
        "Report unexplained or severe muscle pain to a healthcare professional.",
        "Tell your doctor about other medicines you take.",
        "Follow recommended cholesterol and liver monitoring.",
    ],
    "loratadine": [
        "Follow the recommended dose.",
        "Use caution if you experience drowsiness.",
        "Discuss use with a healthcare professional if you have liver disease.",
    ],
    "montelukast": [
        "Use according to the prescribed asthma or allergy treatment plan.",
        "Report significant mood or behavior changes promptly.",
        "Do not use it as a substitute for emergency asthma treatment.",
    ],
    "salbutamol": [
        "Use the inhaler according to your prescribed treatment plan.",
        "Make sure you understand the correct inhaler technique.",
        "Seek urgent medical care for severe or rapidly worsening breathing difficulty.",
        "Tell your healthcare professional if you frequently need rescue doses.",
    ],
    "pantoprazole": [
        "Use according to professional guidance.",
        "Avoid unnecessary prolonged use without medical supervision.",
        "Tell your healthcare professional about other medicines you take.",
    ],
    "diclofenac": [
        "Use only at the recommended dose.",
        "Use caution with stomach ulcers, kidney problems, or cardiovascular disease.",
        "Do not combine with other NSAIDs unless advised.",
        "Avoid excessive alcohol consumption.",
    ],
}


def _normalize_text(value: Any) -> str:
    if value is None:
        return ""

    try:
        if pd.isna(value):
            return ""
    except (TypeError, ValueError):
        pass

    return str(value).strip()


def _normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
    )

    df.rename(columns=COLUMN_ALIASES, inplace=True)

    for column in REQUIRED_COLUMNS:
        if column not in df.columns:
            df[column] = ""

    df = df[REQUIRED_COLUMNS].copy()

    for column in REQUIRED_COLUMNS:
        df[column] = df[column].map(_normalize_text)

    return df


def _empty_dataframe() -> pd.DataFrame:
    return pd.DataFrame(columns=REQUIRED_COLUMNS)


def _search_mask(data: pd.DataFrame, query: str) -> pd.Series:
    searchable_columns = [
        "name",
        "category",
        "type",
        "manufacturer",
        "uses",
        "precautions",
        "side_effects",
        "interactions",
    ]

    mask = pd.Series(False, index=data.index)

    for column in searchable_columns:
        mask |= data[column].str.contains(
            query,
            case=False,
            na=False,
            regex=False,
        )

    return mask


@lru_cache(maxsize=1)
def load_medicine_data() -> pd.DataFrame:
    if not MEDICINE_DATABASE.exists():
        return _empty_dataframe()

    try:
        data = pd.read_csv(
            MEDICINE_DATABASE,
            encoding="utf-8",
        )

        data = _normalize_columns(data)
        data = data[data["name"].str.strip() != ""].copy()

        data.drop_duplicates(
            subset=["name"],
            keep="first",
            inplace=True,
        )

        data.reset_index(drop=True, inplace=True)

        return data

    except (
        FileNotFoundError,
        pd.errors.EmptyDataError,
        pd.errors.ParserError,
        UnicodeDecodeError,
        OSError,
    ):
        return _empty_dataframe()


def refresh_medicine_database() -> None:
    load_medicine_data.cache_clear()


def search_medicine(
    query: str = "",
    category: Optional[str] = None,
    medicine_type: Optional[str] = None,
) -> pd.DataFrame:
    data = load_medicine_data()

    if data.empty:
        return _empty_dataframe()

    query = _normalize_text(query)
    category = _normalize_text(category)
    medicine_type = _normalize_text(medicine_type)

    result = data.copy()

    if category and category.lower() != "all":
        result = result[
            result["category"].str.lower() == category.lower()
        ]

    if medicine_type and medicine_type.lower() != "all":
        result = result[
            result["type"].str.lower() == medicine_type.lower()
        ]

    if query:
        result = result[_search_mask(result, query)]

    return result.reset_index(drop=True)


def get_medicine_details(
    name: str,
) -> Optional[Dict[str, Any]]:
    query = _normalize_text(name)

    if not query:
        return None

    data = load_medicine_data()

    if data.empty:
        return None

    exact_match = data[
        data["name"].str.lower() == query.lower()
    ]

    if not exact_match.empty:
        medicine = exact_match.iloc[0]
    else:
        result = search_medicine(query)

        if result.empty:
            return None

        medicine = result.iloc[0]

    details = medicine.to_dict()
    details["safety"] = medicine_safety_check(details["name"])

    return details


def get_categories() -> List[str]:
    data = load_medicine_data()

    if data.empty:
        return []

    return sorted(
        data.loc[data["category"] != "", "category"]
        .drop_duplicates()
        .tolist()
    )


def medicines_by_category(category: str) -> pd.DataFrame:
    category = _normalize_text(category)

    if not category:
        return _empty_dataframe()

    return search_medicine(category=category)


def get_medicine_types() -> List[str]:
    data = load_medicine_data()

    if data.empty:
        return []

    return sorted(
        data.loc[data["type"] != "", "type"]
        .drop_duplicates()
        .tolist()
    )


def get_manufacturers() -> List[str]:
    data = load_medicine_data()

    if data.empty:
        return []

    return sorted(
        data.loc[data["manufacturer"] != "", "manufacturer"]
        .drop_duplicates()
        .tolist()
    )


def medicine_safety_check(name: str) -> List[str]:
    medicine_name = _normalize_text(name).lower()

    if not medicine_name:
        return DEFAULT_SAFETY_GUIDANCE.copy()

    for medicine, guidance in SAFETY_DATABASE.items():
        if medicine in medicine_name:
            return guidance.copy()

    return DEFAULT_SAFETY_GUIDANCE.copy()


def medicine_ai_response(
    medicine_name: str,
) -> Dict[str, Any]:
    details = get_medicine_details(medicine_name)

    if details is None:
        return {
            "status": "not_found",
            "medicine": _normalize_text(medicine_name),
            "message": (
                "The requested medicine was not found "
                "in the MediMind AI database."
            ),
            "safety": DEFAULT_SAFETY_GUIDANCE.copy(),
            "disclaimer": (
                "This information is educational and is not "
                "a diagnosis or personalized prescription."
            ),
        }

    return {
        "status": "success",
        "medicine": details.get("name", DEFAULT_VALUE),
        "category": details.get("category", DEFAULT_VALUE),
        "type": details.get("type", DEFAULT_VALUE),
        "manufacturer": details.get(
            "manufacturer",
            DEFAULT_VALUE,
        ),
        "uses": details.get("uses", DEFAULT_VALUE),
        "dosage": details.get("dosage", DEFAULT_VALUE),
        "precautions": details.get(
            "precautions",
            DEFAULT_VALUE,
        ),
        "side_effects": details.get(
            "side_effects",
            DEFAULT_VALUE,
        ),
        "interactions": details.get(
            "interactions",
            DEFAULT_VALUE,
        ),
        "storage": details.get(
            "storage",
            DEFAULT_VALUE,
        ),
        "pregnancy": details.get(
            "pregnancy",
            DEFAULT_VALUE,
        ),
        "breastfeeding": details.get(
            "breastfeeding",
            DEFAULT_VALUE,
        ),
        "alcohol": details.get(
            "alcohol",
            DEFAULT_VALUE,
        ),
        "driving": details.get(
            "driving",
            DEFAULT_VALUE,
        ),
        "safety": details.get(
            "safety",
            DEFAULT_SAFETY_GUIDANCE.copy(),
        ),
        "disclaimer": (
            "This information is educational and is not "
            "a diagnosis or personalized prescription."
        ),
    }


def medicine_statistics() -> Dict[str, int]:
    data = load_medicine_data()

    if data.empty:
        return {
            "medicines": 0,
            "categories": 0,
            "types": 0,
            "manufacturers": 0,
        }

    return {
        "medicines": int(len(data)),
        "categories": int(
            data["category"]
            .replace("", pd.NA)
            .dropna()
            .nunique()
        ),
        "types": int(
            data["type"]
            .replace("", pd.NA)
            .dropna()
            .nunique()
        ),
        "manufacturers": int(
            data["manufacturer"]
            .replace("", pd.NA)
            .dropna()
            .nunique()
        ),
    }


def database_available() -> bool:
    data = load_medicine_data()

    return bool(
        not data.empty
        and "name" in data.columns
        and data["name"].ne("").any()
    )


def database_health() -> Dict[str, Any]:
    data = load_medicine_data()

    if data.empty:
        return {
            "status": "offline",
            "available": False,
            "records": 0,
            "columns": 0,
            "missing_columns": REQUIRED_COLUMNS.copy(),
            "database": str(MEDICINE_DATABASE),
        }

    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in data.columns
    ]

    return {
        "status": "healthy" if not missing_columns else "warning",
        "available": True,
        "records": int(len(data)),
        "columns": int(len(data.columns)),
        "missing_columns": missing_columns,
        "database": str(MEDICINE_DATABASE),
    }


def medicine_exists(name: str) -> bool:
    query = _normalize_text(name).lower()

    if not query:
        return False

    data = load_medicine_data()

    if data.empty:
        return False

    return bool(
        data["name"]
        .str.lower()
        .eq(query)
        .any()
    )


def get_medicine_names() -> List[str]:
    data = load_medicine_data()

    if data.empty:
        return []

    return sorted(
        data.loc[data["name"] != "", "name"]
        .drop_duplicates()
        .tolist()
    )