import sqlite3
import os


# Create database folder
os.makedirs("database", exist_ok=True)


# Database file
DB_PATH = "database/medical.db"


conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()



# =========================
# Users Table
# =========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    full_name TEXT NOT NULL,

    email TEXT UNIQUE NOT NULL,

    password TEXT NOT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)
""")



# =========================
# User Profile Table
# =========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS profiles (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    user_id INTEGER,

    age INTEGER,

    height REAL,

    weight REAL,

    bmi REAL,

    FOREIGN KEY(user_id)
    REFERENCES users(id)

)
""")



# =========================
# Health History Table
# =========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS health_history (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    user_id INTEGER,

    bmi REAL,

    health_score INTEGER,

    disease TEXT,

    date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(user_id)
    REFERENCES users(id)

)
""")



conn.commit()

conn.close()



print("✅ MediMind AI Database initialized successfully!")