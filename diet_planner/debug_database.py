#!/usr/bin/env python3
"""
Debug what's actually in the database
"""

import sqlite3
from datetime import datetime, timedelta

def debug_database():
    """Check what's actually in the consumption_log table"""
    
    conn = sqlite3.connect('diet_planner.db')
    cursor = conn.cursor()
    
    print("🔍 Debugging database contents...")
    
    # Check all consumption data for user 1
    cursor.execute('''
        SELECT date, meal_type, food_name, calories, consumed_at
        FROM consumption_log 
        WHERE user_id = 1
        ORDER BY date, meal_type
    ''')
    
    all_data = cursor.fetchall()
    
    print(f"📊 Total records in consumption_log for user 1: {len(all_data)}")
    
    if len(all_data) > 0:
        print(f"\n📋 All consumption records:")
        current_date = None
        for date, meal_type, food_name, calories, consumed_at in all_data:
            if date != current_date:
                print(f"\n📅 {date}:")
                current_date = date
            print(f"   {meal_type}: {food_name} ({calories} cal)")
    
    # Check what the API query returns
    print(f"\n🔍 Testing API query...")
    cursor.execute('''
        SELECT date, meal_type, SUM(calories) as meal_calories
        FROM consumption_log 
        WHERE user_id = 1 
        AND date >= date('now', '-7 days')
        GROUP BY date, meal_type
    ''')
    
    api_data = cursor.fetchall()
    print(f"📊 API query returns {len(api_data)} meal records:")
    
    total_calories = 0
    total_meals = 0
    daily_counts = {}
    
    for date, meal_type, calories in api_data:
        print(f"   {date} {meal_type}: {calories} calories")
        total_calories += calories
        total_meals += 1
        
        # Count meals per day
        if date not in daily_counts:
            daily_counts[date] = 0
        daily_counts[date] += 1
    
    print(f"\n📈 Calculated totals:")
    print(f"   Total calories: {total_calories}")
    print(f"   Total meals: {total_meals}")
    print(f"   Goal percentage: {round((total_meals / 21) * 100)}%")
    
    print(f"\n📊 Daily meal counts:")
    for date, count in daily_counts.items():
        date_obj = datetime.strptime(date, '%Y-%m-%d')
        day_name = date_obj.strftime('%A')
        print(f"   {day_name} ({date}): {count}/3 meals")
    
    conn.close()
    
    print(f"\n💡 If this shows correct data but frontend shows wrong data,")
    print(f"   then the issue is frontend caching or API endpoint mismatch.")

if __name__ == "__main__":
    debug_database()