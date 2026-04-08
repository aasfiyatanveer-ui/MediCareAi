import sqlite3
import os
import json
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'app.db')

def get_conn():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_conn()
    c = conn.cursor()
    c.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            dob TEXT,
            gender TEXT,
            blood_group TEXT,
            profile_pic TEXT,
            email_verified INTEGER DEFAULT 0,
            phone_verified INTEGER DEFAULT 0,
            email_otp TEXT,
            phone_otp TEXT,
            otp_created_at TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            symptoms TEXT NOT NULL,
            temperature REAL,
            weight REAL,
            age INTEGER,
            gender TEXT,
            predicted_disease TEXT NOT NULL,
            confidence REAL,
            extra_notes TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        );
    """)
    conn.commit()
    conn.close()

def create_user(full_name, email, phone, password_hash, dob, gender, blood_group):
    conn = get_conn()
    c = conn.cursor()
    try:
        c.execute("""INSERT INTO users (full_name, email, phone, password_hash, dob, gender, blood_group)
                     VALUES (?,?,?,?,?,?,?)""",
                  (full_name, email, phone, password_hash, dob, gender, blood_group))
        conn.commit()
        return c.lastrowid
    except sqlite3.IntegrityError as e:
        return None
    finally:
        conn.close()

def get_user_by_email(email):
    conn = get_conn()
    c = conn.cursor()
    row = c.execute("SELECT * FROM users WHERE email=?", (email,)).fetchone()
    conn.close()
    return dict(row) if row else None

def get_user_by_id(user_id):
    conn = get_conn()
    c = conn.cursor()
    row = c.execute("SELECT * FROM users WHERE id=?", (user_id,)).fetchone()
    conn.close()
    return dict(row) if row else None

def update_otp(user_id, email_otp=None, phone_otp=None):
    conn = get_conn()
    c = conn.cursor()
    now = datetime.now().isoformat()
    if email_otp:
        c.execute("UPDATE users SET email_otp=?, otp_created_at=? WHERE id=?", (email_otp, now, user_id))
    if phone_otp:
        c.execute("UPDATE users SET phone_otp=?, otp_created_at=? WHERE id=?", (phone_otp, now, user_id))
    conn.commit()
    conn.close()

def verify_email(user_id):
    conn = get_conn()
    c = conn.cursor()
    c.execute("UPDATE users SET email_verified=1, email_otp=NULL WHERE id=?", (user_id,))
    conn.commit()
    conn.close()

def verify_phone(user_id):
    conn = get_conn()
    c = conn.cursor()
    c.execute("UPDATE users SET phone_verified=1, phone_otp=NULL WHERE id=?", (user_id,))
    conn.commit()
    conn.close()

def update_profile(user_id, full_name, dob, gender, blood_group):
    conn = get_conn()
    c = conn.cursor()
    c.execute("""UPDATE users SET full_name=?, dob=?, gender=?, blood_group=? WHERE id=?""",
              (full_name, dob, gender, blood_group, user_id))
    conn.commit()
    conn.close()

def save_prediction(user_id, symptoms, temperature, weight, age, gender, disease, confidence, extra_notes=""):
    conn = get_conn()
    c = conn.cursor()
    c.execute("""INSERT INTO predictions (user_id, symptoms, temperature, weight, age, gender, predicted_disease, confidence, extra_notes)
                 VALUES (?,?,?,?,?,?,?,?,?)""",
              (user_id, json.dumps(symptoms), temperature, weight, age, gender, disease, confidence, extra_notes))
    conn.commit()
    conn.close()

def get_user_history(user_id, limit=20):
    conn = get_conn()
    c = conn.cursor()
    rows = c.execute("""SELECT * FROM predictions WHERE user_id=? ORDER BY created_at DESC LIMIT ?""",
                     (user_id, limit)).fetchall()
    conn.close()
    return [dict(r) for r in rows]

init_db()
