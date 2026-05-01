import sqlite3

conn = sqlite3.connect("data.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task TEXT,
    report TEXT
)
""")

def save_record(task, report):
    cursor.execute("INSERT INTO records (task, report) VALUES (?, ?)", (task, report))
    conn.commit()