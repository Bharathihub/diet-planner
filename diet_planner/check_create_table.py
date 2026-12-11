#!/usr/bin/env python3
"""
Check and create saved_meal_plans table if needed
"""

import sqlite3

try:
    conn = sqlite3.connect('diet_planner.db')
    cursor = conn.cursor()
    
    # Check if saved_meal_plans table exists
    cursor.execute("""
        SELECT name FROM sqlite_master 
        WHERE type='table' AND name='saved_meal_plans'
    """)
    
    table_exists = cursor.fetchone()
    
    if table_exists:
        print('✅ saved_meal_plans table exists')
        
        # Show table structure
        cursor.execute('PRAGMA table_info(saved_meal_plans)')
        columns = cursor.fetchall()
        print('Table structure:')
        for col in columns:
            print(f'  {col[1]} ({col[2]})')
    else:
        print('❌ saved_meal_plans table does not exist')
        print('Creating table...')
        
        cursor.execute("""
            CREATE TABLE saved_meal_plans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                plan_data TEXT NOT NULL,
                selected_foods TEXT,
                is_active INTEGER DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        """)
        
        conn.commit()
        print('✅ saved_meal_plans table created')
    
    conn.close()
    
except Exception as e:
    print(f'❌ Error: {e}')