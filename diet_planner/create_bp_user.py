#!/usr/bin/env python3
"""
Create a user with BP condition for testing
"""

import sqlite3
import bcrypt

def create_bp_user():
    """Create a user with BP condition"""
    
    conn = sqlite3.connect("diet_planner.db")
    cur = conn.cursor()
    
    # Check if user already exists
    cur.execute("SELECT id, health_conditions FROM users WHERE name=?", ("bp_user",))
    existing = cur.fetchone()
    
    if existing:
        print(f"User 'bp_user' already exists with ID {existing[0]} and condition '{existing[1]}'")
        # Update the condition to BP
        cur.execute("UPDATE users SET health_conditions=? WHERE name=?", ("bp", "bp_user"))
        conn.commit()
        print("✅ Updated user condition to 'bp'")
        user_id = existing[0]
    else:
        # Create new user with BP condition
        hashed_pw = bcrypt.hashpw("password123".encode("utf-8"), bcrypt.gensalt())
        
        cur.execute("""
            INSERT INTO users (name, age, weight, height, activity_level, health_conditions, password, email, phone)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            "bp_user",
            45,
            75.0,
            170.0,
            "moderate",
            "bp",
            hashed_pw,
            "bp@test.com",
            "1234567890"
        ))
        
        user_id = cur.lastrowid
        conn.commit()
        print(f"✅ Created new BP user with ID {user_id}")
    
    # Verify the user
    cur.execute("SELECT id, name, health_conditions FROM users WHERE id=?", (user_id,))
    user = cur.fetchone()
    print(f"User details: ID={user[0]}, Name={user[1]}, Condition={user[2]}")
    
    conn.close()
    return user_id

if __name__ == "__main__":
    create_bp_user()