#!/usr/bin/env python3

import sqlite3
from datetime import datetime, timedelta

def debug_consumption_log():
    """Debug the consumption log to see what's causing consistent 2/3 meals per day"""
    
    conn = sqlite3.connect('diet_planner.db')
    cur = conn.cursor()
    
    # Get current week dates
    today_date = datetime.now()
    days_since_sunday = today_date.weekday() + 1 if today_date.weekday() != 6 else 0
    week_start = today_date - timedelta(days=days_since_sunday)
    week_end = week_start + timedelta(days=6)
    
    print(f"=== CONSUMPTION LOG DEBUG ===")
    print(f"Current week: {week_start.strftime('%Y-%m-%d')} to {week_end.strftime('%Y-%m-%d')}")
    
    # Get all consumption for user 50 this week
    cur.execute("""
        SELECT date, meal_type, calories, protein, carbs, fat
        FROM consumption_log 
        WHERE user_id=50 AND date >= ? AND date <= ?
        ORDER BY date, meal_type
    """, (week_start.strftime("%Y-%m-%d"), week_end.strftime("%Y-%m-%d")))
    
    consumption_data = cur.fetchall()
    
    print(f"\n=== RAW CONSUMPTION DATA ===")
    print(f"Total records: {len(consumption_data)}")
    
    # Group by date
    by_date = {}
    for record in consumption_data:
        date, meal_type, calories, protein, carbs, fat = record
        if date not in by_date:
            by_date[date] = []
        by_date[date].append({
            'meal_type': meal_type,
            'calories': calories
        })
    
    for date in sorted(by_date.keys()):
        meals = by_date[date]
        meal_types = [m['meal_type'] for m in meals if m['meal_type'] != 'water']
        print(f"\n{date}: {len(meal_types)} meals")
        for meal in meals:
            if meal['meal_type'] != 'water':
                print(f"  - {meal['meal_type']}: {meal['calories']} cal")
    
    # Check if there are duplicate entries or old test data
    print(f"\n=== CHECKING FOR DUPLICATES ===")
    cur.execute("""
        SELECT date, meal_type, COUNT(*) as count
        FROM consumption_log 
        WHERE user_id=50 AND date >= ? AND date <= ? AND meal_type != 'water'
        GROUP BY date, meal_type
        HAVING COUNT(*) > 1
        ORDER BY date, meal_type
    """, (week_start.strftime("%Y-%m-%d"), week_end.strftime("%Y-%m-%d")))
    
    duplicates = cur.fetchall()
    if duplicates:
        print("Found duplicates:")
        for date, meal_type, count in duplicates:
            print(f"  {date} {meal_type}: {count} entries")
    else:
        print("No duplicates found")
    
    # Check when these entries were created (remove this section since no created_at column)
    print(f"\n=== MEAL TYPE DISTRIBUTION ===")
    cur.execute("""
        SELECT meal_type, COUNT(*) as count
        FROM consumption_log 
        WHERE user_id=50 AND date >= ? AND date <= ? AND meal_type != 'water'
        GROUP BY meal_type
        ORDER BY meal_type
    """, (week_start.strftime("%Y-%m-%d"), week_end.strftime("%Y-%m-%d")))
    
    meal_counts = cur.fetchall()
    print("Meal type counts:")
    for meal_type, count in meal_counts:
        print(f"  {meal_type}: {count} entries")
    
    conn.close()

if __name__ == "__main__":
    debug_consumption_log()