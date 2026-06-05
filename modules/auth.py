import sqlite3
import hashlib

conn = sqlite3.connect("data/users.db", check_same_thread=False)
cursor = conn.cursor()

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username,password):
    cursor.execute(
        "INSERT INTO users(username,password) VALUES(?,?)",
        (username,hash_password(password))
    )
    conn.commit()

def login_user(username,password):
    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username,hash_password(password))
    )
    return cursor.fetchone()