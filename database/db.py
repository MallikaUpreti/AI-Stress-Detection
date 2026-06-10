import sqlite3
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "stress_history.db")


def init_db():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sleep REAL,
            work REAL,
            screen REAL,
            exercise REAL,
            social REAL,
            caffeine REAL,
            stress_level TEXT,
            date TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_record(values, stress_level):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO history
        (sleep, work, screen, exercise, social, caffeine, stress_level, date)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (*values, stress_level, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))

    conn.commit()
    conn.close()


def get_history():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT sleep, work, screen, exercise, social, caffeine, stress_level, date
        FROM history
        ORDER BY date DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows
