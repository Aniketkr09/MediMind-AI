import sqlite3
import os
from datetime import datetime


DB_PATH = "database/medical.db"



# ==========================
# CREATE TABLES
# ==========================

def create_health_tables():

    os.makedirs(
        "database",
        exist_ok=True
    )


    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()


    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS profiles
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER,

            age INTEGER,

            height REAL,

            weight REAL,

            bmi REAL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )



    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS health_history
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER,

            bmi REAL,

            health_score INTEGER,

            disease TEXT,

            date TEXT
        )
        """
    )


    conn.commit()

    conn.close()



# ==========================
# SAVE USER PROFILE
# ==========================

def save_profile(
        user_id,
        age,
        height,
        weight,
        bmi
):


    conn = sqlite3.connect(
        DB_PATH
    )


    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT INTO profiles
        (
            user_id,
            age,
            height,
            weight,
            bmi
        )

        VALUES (?, ?, ?, ?, ?)

        """,

        (
            user_id,
            age,
            height,
            weight,
            bmi
        )
    )


    conn.commit()

    conn.close()



# ==========================
# GET USER BMI
# ==========================

def get_user_bmi(user_id):


    conn = sqlite3.connect(
        DB_PATH
    )


    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT bmi

        FROM profiles

        WHERE user_id=?

        ORDER BY id DESC

        LIMIT 1

        """,

        (
            user_id,
        )
    )


    result = cursor.fetchone()


    conn.close()


    if result:

        return result[0]


    return 0




# ==========================
# SAVE AI PREDICTION HISTORY
# ==========================

def save_health_data(
        user_id,
        bmi,
        health_score,
        disease
):


    conn = sqlite3.connect(
        DB_PATH
    )


    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT INTO health_history
        (
            user_id,
            bmi,
            health_score,
            disease,
            date
        )

        VALUES (?, ?, ?, ?, ?)

        """,

        (
            user_id,
            bmi,
            health_score,
            disease,
            datetime.now().strftime("%Y-%m-%d")
        )
    )


    conn.commit()

    conn.close()




# ==========================
# GET HEALTH HISTORY
# ==========================

def get_health_history(user_id):


    conn = sqlite3.connect(
        DB_PATH
    )


    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT

        bmi,

        health_score,

        disease,

        date


        FROM health_history


        WHERE user_id=?


        ORDER BY id DESC

        """,

        (
            user_id,
        )
    )


    data = cursor.fetchall()


    conn.close()


    return data