#!/usr/bin/env python3
"""
Check what consumption data exists in the database
"""

import sqlite3
from datetime import datetime, timedelta

def check_consumption_data():
    print("🔍 Checking Consumption Data")
    print("=" * 50)
    
    conn = sqlite3.connect("diet_planner.db")
    cur = conn.cursor()
    
    # Check all consumption data for user 50
    user_id = 50
    
    print(f"Consumption data for user {user_id}:")
    cur.execute("""
        SELECT date, meal_type, food_name, COUNT(*) as count
        FROM consumption_log 
        WHERE user_id=?
        GROUP BY date, meal_type
        ORDER BY date DESC
    """, (user_id,))
    
    rows = cur.fetchall()
    
    if rows:
        print(f"Found {len(rows)} consumption entries:")
        for date, meal_type, food_name, count in rows:
            print(f"  {date} - {meal_type}: {count} entries")
    else:
        print("No consumption data found")
    
    # Check current week dates
    today = datetime.now()
    days_since_sunday = today.weekday() + 1 if today.weekday() != 6 else 0
    week_start = today - timedelta(days=days_since_sunday)
    
    print(f"\nCurrent week: {week_start.strftime('%Y-%m-%d')} to {(week_start + timedelta(days=6)).strftime('%Y-%m-%d')}")
    
    week_dates = []
    for i in range(7):
        date = (week_start + timedelta(days=i)).strftime("%Y-%m-%d")
        week_dates.append(date)
    
    print(f"Week dates: {week_dates}")
    
    # Check consumption for current week
    cur.execute("""
        SELECT date, meal_type, COUNT(*) as count
        FROM consumption_log 
        WHERE user_id=? AND date IN ({})
        GROUP BY date, meal_type
    """.format(','.join(['?' for _ in week_dates])), [user_id] + week_dates)
    
    current_week_data = cur.fetchall()
    
    if current_week_data:
        print(f"\nCurrent week consumption:")
        for date, meal_type, count in current_week_data:
            print(f"  {date} - {meal_type}: {count} entries")
    else:
        print("\nNo consumption data for current week")
    
    conn.close()

if __name__ == "__main__":
    check_consumption_data()