#!/usr/bin/env python3
"""
Create exact pattern from reference image:
Sun(2/3), Mon(1/3), Tue(1/3), Wed(2/3), Thu(2/3), Fri(3/3), Sat(2/3)
"""

import sqlite3
import requests
from datetime import datetime, timedelta

BASE_URL = 'http://127.0.0.1:5000'

def create_reference_pattern():
    """Create exact pattern from reference image"""
    
    user_id = 1
    
    # Clear existing consumption data
    print("🧹 Clearing existing consumption data...")
    conn = sqlite3.connect('diet_planner.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM consumption_log WHERE user_id = ?', (user_id,))
    conn.commit()
    conn.close()
    
    # Calculate this week's dates (Sunday to Saturday)
    today = datetime.now()
    days_since_sunday = (today.weekday() + 1) % 7
    week_start_sunday = today - timedelta(days=days_since_sunday)
    
    # Exact pattern from reference image
    meal_pattern = {
        'Sunday': 2,    # 2/3 meals - TALL bar (70px)
        'Monday': 1,    # 1/3 meals - SHORT bar (35px)
        'Tuesday': 1,   # 1/3 meals - SHORT bar (35px)
        'Wednesday': 2, # 2/3 meals - TALL bar (70px)
        'Thursday': 2,  # 2/3 meals - TALL bar (70px)
        'Friday': 3,    # 3/3 meals - FULL bar (100px) GREEN
        'Saturday': 2   # 2/3 meals - TALL bar (70px)
    }
    
    print("📊 Creating reference pattern:")
    print("   Expected bar heights:")
    print("   🔵 Sun(2/3): 70px - TALL")
    print("   🔵 Mon(1/3): 35px - SHORT")
    print("   🔵 Tue(1/3): 35px - SHORT")
    print("   🔵 Wed(2/3): 70px - TALL")
    print("   🔵 Thu(2/3): 70px - TALL")
    print("   🟢 Fri(3/3): 100px - FULL (GREEN)")
    print("   🔵 Sat(2/3): 70px - TALL")
    
    days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    total_meals_created = 0
    
    for i, day in enumerate(days):
        day_date = (week_start_sunday + timedelta(days=i)).strftime('%Y-%m-%d')
        meals_for_day = meal_pattern[day]
        
        expected_height = 35 if meals_for_day == 1 else (70 if meals_for_day == 2 else 100)
        print(f"\n📅 {day}: Creating {meals_for_day} meals (Expected height: {expected_height}px)")
        
        # Create meals based on pattern
        meal_types = ['morning', 'afternoon', 'dinner']
        
        for meal_idx in range(meals_for_day):
            meal_type = meal_types[meal_idx]
            
            foods = [
                {'food': f'{day} meal', 'calories': 300, 'protein': 10, 'carbs': 40, 'fat': 8}
            ]
            
            try:
                response = requests.post(f'{BASE_URL}/mark_consumed_for_date', json={
                    'user_id': user_id,
                    'meal_type': meal_type,
                    'date': day_date,
                    'foods': foods
                })
                
                if response.status_code == 200:
                    meal_display = meal_type.replace('morning', 'breakfast').replace('afternoon', 'lunch')
                    print(f"   ✅ {meal_display}")
                    total_meals_created += 1
                else:
                    print(f"   ❌ Failed {meal_type}: {response.text}")
                    
            except Exception as e:
                print(f"   ❌ Error {meal_type}: {e}")
    
    print(f"\n📈 Created {total_meals_created} meals total")
    
    # Verify the pattern
    print(f"\n🔍 Verifying bar heights...")
    
    try:
        response = requests.get(f'{BASE_URL}/get_weekly_dashboard/{user_id}')
        if response.status_code == 200:
            dashboard_data = response.json()
            weekly_stats = dashboard_data.get('weekly_dashboard', {})
            daily_breakdown = weekly_stats.get('daily_breakdown', {})
            
            print(f"📊 Bar Heights Verification:")
            
            for day in days:
                if day in daily_breakdown:
                    data = daily_breakdown[day]
                    meals_consumed = data.get('meals_consumed', 0)
                    is_complete = data.get('is_complete', False)
                    
                    # Calculate expected height
                    if meals_consumed == 1:
                        expected_height = "35px (SHORT)"
                        bar_type = "🔵 SHORT"
                    elif meals_consumed == 2:
                        expected_height = "70px (TALL)"
                        bar_type = "🔵 TALL"
                    elif meals_consumed == 3:
                        expected_height = "100px (FULL)"
                        bar_type = "🟢 FULL"
                    else:
                        expected_height = "10px (NONE)"
                        bar_type = "⚫ NONE"
                    
                    print(f"   {bar_type} {day}: {meals_consumed}/3 → {expected_height}")
            
            print(f"\n🎯 Expected Visual Result:")
            print(f"   Monday & Tuesday should be noticeably SHORT")
            print(f"   Friday should be the tallest (GREEN)")
            print(f"   Sun, Wed, Thu, Sat should be medium height")
                
        else:
            print(f"❌ Failed to get dashboard: {response.text}")
            
    except Exception as e:
        print(f"❌ Error verifying: {e}")
    
    print(f"\n🚀 Reference pattern created!")
    print(f"💡 The frontend bars should now show clear height differences.")

if __name__ == "__main__":
    create_reference_pattern()