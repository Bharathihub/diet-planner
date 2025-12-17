import sqlite3

# Connect to your existing database file
conn = sqlite3.connect("diet_planner.db")
cur = conn.cursor()

# Add new columns (will only work once; running again will error if column already exists)
try:
    cur.execute("ALTER TABLE users ADD COLUMN email TEXT;")
    print("Added 'email' column")
except Exception as e:
    print("Email column already exists or error:", e)

try:
    cur.execute("ALTER TABLE users ADD COLUMN phone TEXT;")
    print("Added 'phone' column")
except Exception as e:
    print("Phone column already exists or error:", e)
    import sqlite3
conn = sqlite3.connect("diet_planner.db")
cur = conn.cursor()
cur.execute("PRAGMA table_info(users);")
print(cur.fetchall())
conn.close()


conn.commit()
conn.close()
print("Migration complete!")
