import sqlite3
import pandas as pd

# Connect to Database
conn = sqlite3.connect("ascendx.db", check_same_thread=False)

cursor = conn.cursor()

# Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS productivity_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    log_date TEXT,
    study_hours INTEGER,
    sleep_hours INTEGER,
    mood TEXT,
    distractions TEXT,
    tasks_completed INTEGER,
    productivity_rating INTEGER
)
""")

conn.commit()


# Insert Data Function
def insert_log(
    log_date,
    study_hours,
    sleep_hours,
    mood,
    distractions,
    tasks_completed,
    productivity_rating
):

    cursor.execute("""
    INSERT INTO productivity_logs (
        log_date,
        study_hours,
        sleep_hours,
        mood,
        distractions,
        tasks_completed,
        productivity_rating
    )
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        log_date,
        study_hours,
        sleep_hours,
        mood,
        distractions,
        tasks_completed,
        productivity_rating
    ))

    conn.commit()


# Fetch All Logs
def fetch_logs():

    cursor.execute("SELECT * FROM productivity_logs")

    rows = cursor.fetchall()

    columns = [
    "ID",
    "Date",
    "Study Hours",
    "Sleep Hours",
    "Mood",
    "Distractions",
    "Tasks Completed",
    "Productivity Rating"
]

    df = pd.DataFrame(rows, columns=columns)

    return df