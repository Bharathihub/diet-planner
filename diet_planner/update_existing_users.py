import sqlite3

def update_existing_users():
    """Add diet_preference column to existing users table and set default values"""
    
    conn = sqlite3.connect("diet_planner.db")
    cursor = conn.cursor()
    
    try:
        # Check if diet_preference column already exists
        cursor.execute("PRAGMA table_info(users)")
        columns = [column[1] for column in cursor.fetchall()]
        
        if 'diet_preference' not in columns:
            # Add the column
            cursor.execute("ALTER TABLE users ADD COLUMN diet_preference TEXT DEFAULT 'veg'")
            print("✅ Added diet_preference column to users table")
        else:
            print("✅ diet_preference column already exists")
        
        # Update existing users to have default 'veg' preference
        cursor.execute("UPDATE users SET diet_preference = 'veg' WHERE diet_preference IS NULL")
        updated_rows = cursor.rowcount
        
        conn.commit()
        print(f"✅ Updated {updated_rows} existing users with default 'veg' preference")
        
        # Show current users
        cursor.execute("SELECT id, name, diet_preference FROM users")
        users = cursor.fetchall()
        
        print(f"\nCurrent users in database:")
        for user in users:
            print(f"  ID: {user[0]}, Name: {user[1]}, Diet: {user[2]}")
            
    except Exception as e:
        print(f"❌ Error updating database: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    update_existing_users()