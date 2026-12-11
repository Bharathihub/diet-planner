#!/usr/bin/env python3
"""
Check the actual database schema
"""

import sqlite3

def check_db_schema():
    """Check the current database schema"""
    
    conn = sqlite3.connect('diet_planner.db')
    cursor = conn.cursor()
    
    # Get table info for consumption_log
    cursor.execute("PRAGMA table_info(consumption_log)")
    columns = cursor.fetchall()
    
    print("📊 Current consumption_log table schema:")
    for column in columns:
        print(f"   {column[1]} ({column[2]}) - {column}")
    
    # Check if we have any data
    cursor.execute("SELECT COUNT(*) FROM consumption_log")
    count = cursor.fetchone()[0]
    print(f"\n📈 Total records in consumption_log: {count}")
    
    if count > 0:
        # Show sample data
        cursor.execute("SELECT * FROM consumption_log LIMIT 3")
        sample_data = cursor.fetchall()
        print(f"\n🔍 Sample data:")
        for row in sample_data:
            print(f"   {row}")
    
    conn.close()

if __name__ == "__main__":
    check_db_schema()