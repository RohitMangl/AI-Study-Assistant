import sqlite3

conn = sqlite3.connect("data/users.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
username TEXT,
password TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS study_logs(
id INTEGER PRIMARY KEY AUTOINCREMENT,
username TEXT,
activity TEXT
)
""")

conn.commit()