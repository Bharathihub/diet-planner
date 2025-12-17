import sqlite3

def init_db():
    conn = sqlite3.connect("diet_planner.db")
    cursor = conn.cursor()

    # ---------------- Users Table ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        weight REAL,
        height REAL,
        activity_level TEXT DEFAULT '',
        health_conditions TEXT,
        password TEXT
        )
    """)
    
    # ---------------- Foods Table ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS foods (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        food TEXT,
        calories REAL,
        protein REAL,
        carbs REAL,
        fat REAL,
        safe_for TEXT,   -- e.g. "diabetes, hypertension"
        meal TEXT,       -- morning, afternoon, dinner
        price REAL       -- cost per serving
    )
    """)

    # ---------------- Reminders Table ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reminders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        type TEXT,
        message TEXT,
        time TEXT,
        last_checkup TEXT,
        frequency TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    # ---------------- Feedback Table ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS feedback (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        rating INTEGER,
        notes TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    conn.commit()
    conn.close()
    print("✨ diet_planner.db initialized successfully with login support!")
