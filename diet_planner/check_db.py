import sqlite3

# Check database structure and content
conn = sqlite3.connect("diet_planner.db")
cur = conn.cursor()

# Check users table structure
cur.execute("PRAGMA table_info(users)")
columns = cur.fetchall()
print("Users table columns:")
for col in columns:
    print(f"  {col}")

# Check if there are any users
cur.execute("SELECT COUNT(*) FROM users")
user_count = cur.fetchone()[0]
print(f"\nNumber of users: {user_count}")

if user_count > 0:
    cur.execute("SELECT id, name FROM users")
    users = cur.fetchall()
    print("Existing users:")
    for user in users:
        print(f"  ID: {user[0]}, Name: {user[1]}")

conn.close()