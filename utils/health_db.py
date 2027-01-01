"""Small, parameterised SQLite persistence layer for MediMind AI."""

from contextlib import contextmanager
from datetime import date, datetime
from pathlib import Path
import sqlite3


DB_PATH = Path(__file__).resolve().parent.parent / "database" / "medical.db"


@contextmanager
def connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH, timeout=15)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def create_health_tables():
    """Create application tables and safely add new fields to old databases."""
    with connection() as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS profiles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                age INTEGER, height REAL, weight REAL, bmi REAL, activity TEXT NOT NULL DEFAULT '',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS health_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                bmi REAL, health_score INTEGER, disease TEXT,
                date TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS wellness_checkins (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                checkin_date TEXT NOT NULL,
                water_glasses INTEGER NOT NULL DEFAULT 0,
                sleep_hours REAL NOT NULL DEFAULT 0,
                steps INTEGER NOT NULL DEFAULT 0,
                mood TEXT NOT NULL DEFAULT 'Not recorded',
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(user_id, checkin_date)
            );
            CREATE TABLE IF NOT EXISTS symptom_notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                recorded_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                symptoms TEXT NOT NULL,
                severity TEXT NOT NULL,
                duration_days INTEGER NOT NULL,
                notes TEXT NOT NULL DEFAULT ''
            );
            CREATE TABLE IF NOT EXISTS medications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                name TEXT NOT NULL,
                instructions TEXT NOT NULL DEFAULT '',
                prescriber TEXT NOT NULL DEFAULT '',
                start_date TEXT NOT NULL,
                end_date TEXT NOT NULL DEFAULT '',
                status TEXT NOT NULL DEFAULT 'Active' CHECK(status IN ('Active','Paused','Stopped')),
                notes TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS appointments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                appointment_at TEXT NOT NULL,
                clinician TEXT NOT NULL DEFAULT '',
                location TEXT NOT NULL DEFAULT '',
                purpose TEXT NOT NULL DEFAULT '',
                questions TEXT NOT NULL DEFAULT '',
                status TEXT NOT NULL DEFAULT 'Planned' CHECK(status IN ('Planned','Completed','Cancelled')),
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE INDEX IF NOT EXISTS idx_history_user_date ON health_history(user_id, date);
            CREATE INDEX IF NOT EXISTS idx_symptom_notes_user_date ON symptom_notes(user_id, recorded_at);
            CREATE INDEX IF NOT EXISTS idx_medications_user_status ON medications(user_id, status);
            CREATE INDEX IF NOT EXISTS idx_appointments_user_date ON appointments(user_id, appointment_at);
        """)
        # Upgrade databases created by earlier releases without discarding records.
        profile_columns = {row["name"] for row in conn.execute("PRAGMA table_info(profiles)")}
        if "created_at" not in profile_columns:
            conn.execute("ALTER TABLE profiles ADD COLUMN created_at TEXT NOT NULL DEFAULT ''")
        if "activity" not in profile_columns:
            conn.execute("ALTER TABLE profiles ADD COLUMN activity TEXT NOT NULL DEFAULT ''")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_profiles_user_date ON profiles(user_id, created_at)")


create_health_tables()


def save_profile(user_id, age, height, weight, bmi, activity=""):
    with connection() as conn:
        conn.execute(
            "INSERT INTO profiles(user_id,age,height,weight,bmi,activity,created_at) VALUES(?,?,?,?,?,?,?)",
            (user_id, age, height, weight, bmi, activity, datetime.now().isoformat(timespec="seconds")),
        )


def get_latest_profile(user_id):
    with connection() as conn:
        return conn.execute(
            "SELECT age,height,weight,bmi,activity,created_at FROM profiles WHERE user_id=? ORDER BY id DESC LIMIT 1",
            (user_id,),
        ).fetchone()


def get_user_bmi(user_id):
    profile = get_latest_profile(user_id)
    return profile["bmi"] if profile else 0


def save_health_data(user_id, bmi, health_score, disease="Wellness check-in"):
    with connection() as conn:
        conn.execute(
            "INSERT INTO health_history(user_id,bmi,health_score,disease,date) VALUES(?,?,?,?,?)",
            (user_id, bmi, health_score, disease, date.today().isoformat()),
        )


def get_health_history(user_id, limit=90):
    with connection() as conn:
        return conn.execute(
            "SELECT bmi,health_score,disease,date FROM health_history WHERE user_id=? ORDER BY date DESC,id DESC LIMIT ?",
            (user_id, limit),
        ).fetchall()


def save_wellness_checkin(user_id, water_glasses, sleep_hours, steps, mood):
    with connection() as conn:
        conn.execute(
            """INSERT INTO wellness_checkins(user_id,checkin_date,water_glasses,sleep_hours,steps,mood)
               VALUES(?,?,?,?,?,?) ON CONFLICT(user_id,checkin_date) DO UPDATE SET
               water_glasses=excluded.water_glasses,sleep_hours=excluded.sleep_hours,
               steps=excluded.steps,mood=excluded.mood,updated_at=CURRENT_TIMESTAMP""",
            (user_id, date.today().isoformat(), water_glasses, sleep_hours, steps, mood),
        )


def get_today_checkin(user_id):
    with connection() as conn:
        return conn.execute(
            "SELECT * FROM wellness_checkins WHERE user_id=? AND checkin_date=?",
            (user_id, date.today().isoformat()),
        ).fetchone()


def get_wellness_history(user_id, limit=30):
    with connection() as conn:
        return conn.execute(
            "SELECT checkin_date,water_glasses,sleep_hours,steps,mood FROM wellness_checkins WHERE user_id=? ORDER BY checkin_date DESC LIMIT ?",
            (user_id, limit),
        ).fetchall()


def get_user_counts(user_id):
    with connection() as conn:
        return {
            "snapshots": conn.execute("SELECT COUNT(*) FROM health_history WHERE user_id=?", (user_id,)).fetchone()[0],
            "checkins": conn.execute("SELECT COUNT(*) FROM wellness_checkins WHERE user_id=?", (user_id,)).fetchone()[0],
        }


def export_user_data(user_id):
    """Return only the signed-in account's saved health records for portability."""
    with connection() as conn:
        queries = {
            "profiles": "SELECT age,height,weight,bmi,activity,created_at FROM profiles WHERE user_id=? ORDER BY id",
            "wellness_checkins": "SELECT checkin_date,water_glasses,sleep_hours,steps,mood,updated_at FROM wellness_checkins WHERE user_id=? ORDER BY checkin_date",
            "symptom_notes": "SELECT recorded_at,symptoms,severity,duration_days,notes FROM symptom_notes WHERE user_id=? ORDER BY recorded_at,id",
            "health_history": "SELECT bmi,health_score,disease,date FROM health_history WHERE user_id=? ORDER BY date,id",
            "medications": "SELECT name,instructions,prescriber,start_date,end_date,status,notes,created_at FROM medications WHERE user_id=? ORDER BY created_at",
            "appointments": "SELECT appointment_at,clinician,location,purpose,questions,status,created_at FROM appointments WHERE user_id=? ORDER BY appointment_at",
        }
        return {
            name: [dict(row) for row in conn.execute(query, (user_id,)).fetchall()]
            for name, query in queries.items()
        }


def get_medications(user_id):
    with connection() as conn:
        return conn.execute("SELECT * FROM medications WHERE user_id=? ORDER BY CASE status WHEN 'Active' THEN 0 WHEN 'Paused' THEN 1 ELSE 2 END, name COLLATE NOCASE", (user_id,)).fetchall()


def save_medication(user_id, name, instructions, prescriber, start_date, end_date="", status="Active", notes=""):
    with connection() as conn:
        conn.execute("INSERT INTO medications(user_id,name,instructions,prescriber,start_date,end_date,status,notes) VALUES(?,?,?,?,?,?,?,?)", (user_id, name.strip()[:120], instructions.strip()[:300], prescriber.strip()[:120], start_date, end_date, status, notes.strip()[:600]))


def update_medication_status(user_id, medication_id, status):
    if status not in {"Active", "Paused", "Stopped"}:
        return
    with connection() as conn:
        conn.execute("UPDATE medications SET status=? WHERE id=? AND user_id=?", (status, medication_id, user_id))


def delete_medication(user_id, medication_id):
    with connection() as conn:
        conn.execute("DELETE FROM medications WHERE id=? AND user_id=?", (medication_id, user_id))


def get_appointments(user_id):
    with connection() as conn:
        return conn.execute("SELECT * FROM appointments WHERE user_id=? ORDER BY appointment_at", (user_id,)).fetchall()


def save_appointment(user_id, appointment_at, clinician, location, purpose, questions=""):
    with connection() as conn:
        conn.execute("INSERT INTO appointments(user_id,appointment_at,clinician,location,purpose,questions) VALUES(?,?,?,?,?,?)", (user_id, appointment_at, clinician.strip()[:120], location.strip()[:200], purpose.strip()[:300], questions.strip()[:1000]))


def update_appointment_status(user_id, appointment_id, status):
    if status not in {"Planned", "Completed", "Cancelled"}:
        return
    with connection() as conn:
        conn.execute("UPDATE appointments SET status=? WHERE id=? AND user_id=?", (status, appointment_id, user_id))


def delete_appointment(user_id, appointment_id):
    with connection() as conn:
        conn.execute("DELETE FROM appointments WHERE id=? AND user_id=?", (appointment_id, user_id))


def save_symptom_note(user_id, symptoms, severity, duration_days, notes=""):
    with connection() as conn:
        conn.execute(
            "INSERT INTO symptom_notes(user_id,symptoms,severity,duration_days,notes) VALUES(?,?,?,?,?)",
            (user_id, ", ".join(symptoms), severity, duration_days, notes.strip()[:600]),
        )


def get_symptom_notes(user_id, limit=30):
    with connection() as conn:
        return conn.execute(
            "SELECT recorded_at,symptoms,severity,duration_days,notes FROM symptom_notes WHERE user_id=? ORDER BY recorded_at DESC,id DESC LIMIT ?",
            (user_id, limit),
        ).fetchall()
