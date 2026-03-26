import sqlite3


# create database and tables
def setup_db():
    conn = sqlite3.connect("project.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS countries (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        capital TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS businesses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        country_id INTEGER,
        name TEXT
    )
    """)

    conn.commit()
    return conn, cursor


# save one country and return its id
def save_country(cursor, conn, name, capital):
    cursor.execute(
        "INSERT INTO countries (name, capital) VALUES (?, ?)",
        (name, capital),
    )
    conn.commit()
    return cursor.lastrowid


# save one business
def save_business(cursor, country_id, business_name):
    cursor.execute(
        "INSERT INTO businesses (country_id, name) VALUES (?, ?)",
        (country_id, business_name),
    )
