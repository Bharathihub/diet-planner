import sqlite3

def fix_database():
    conn = sqlite3.connect("diet_planner.db")
    cur = conn.cursor()
    
    # Check if email and phone columns exist
    cur.execute("PRAGMA table_info(users)")
    columns = [col[1] for col in cur.fetchall()]
    
    # Add missing columns if they don't exist
    if 'email' not in columns:
        cur.execute("ALTER TABLE users ADD COLUMN email TEXT DEFAULT ''")
        print("Added email column")
    
    if 'phone' not in columns:
        cur.execute("ALTER TABLE users ADD COLUMN phone TEXT DEFAULT ''")
        print("Added phone column")
    
    conn.commit()
    conn.close()
    print("Database schema fixed!")

if __name__ == "__main__":
    fix_database()