#!/usr/bin/env python3
"""
Create demo data with varied meal consumption to show different bar heights
Based on the reference image: Sun(2/3), Mon(1/3), Tue(1/3), Wed(2/3), Thu(2/3), Fri(3/3), Sat(2/3)
"""

import sqlite3
import requests
from datetime import datetime, timedelta

BASE_URL = 'http://127.0.0.1:5000'

def create_varied_demo_data():
    """Create demo data with varied meal consumption for different bar heights"""
    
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
    
    # Define varied meal pattern from reference image
    meal_pattern = {
        'Sunday': 2,    # 2/3 meals - tall bar
        'Monday': 1,    # 1/3 meals - short bar
        'Tuesday': 1,   # 1/3 meals - short bar
        'Wednesday': 2, # 2/3 meals - tall bar
        'Thursday': 2,  # 2/3 meals - tall bar
        'Friday': 3,    # 3/3 meals - full bar (green)
        'Saturday': 2   # 2/3 meals - tall bar
    }
    
    # Total: 13 meals out of 21 = 62%
    
    print("📊 Creating varied demo data for different bar heights:")
    print("   Pattern: Sun(2/3), Mon(1/3), Tue(1/3), Wed(2/3), Thu(2/3), Fri(3/3), Sat(2/3)")
    print("   Total: 13/21 meals = 62%")
    
    days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    total_meals_created = 0
    total_calories = 0
    
    for i, day in enumerate(days):
        day_date = (week_start_sunday + timedelta(days=i)).strftime('%Y-%m-%d')
        meals_for_day = meal_pattern[day]
        
        print(f"\n📅 {day} ({day_date}): Creating {meals_for_day} meals")
        
        # Create meals based on pattern
        meal_types = ['morning', 'afternoon', 'dinner']
        
        for meal_idx in range(meals_for_day):
            meal_type = meal_types[meal_idx]
            
            # Varied calories for each meal
            calories_per_meal = 350  # Base calories
            foods = [
                {'food': f'{day} {meal_type} meal', 'calories': calories_per_meal, 'protein': 12, 'carbs': 45, 'fat': 8}
            ]
            
            try:
                response = requests.post(f'{BASE_URL}/mark_consumed_for_date', json={
                    'user_id': user_id,
                    'meal_type': meal_type,
                    'date': day_date,
                    'foods': foods
                })
                
                if response.status_code == 200:
                    result = response.json()
                    meal_display = meal_type.replace('morning', 'breakfast').replace('afternoon', 'lunch')
                    print(f"   ✅ {meal_display}: {calories_per_meal} calories")
                    total_meals_created += 1
                    total_calories += calories_per_meal
                else:
                    print(f"   ❌ Failed to create {meal_type}: {response.text}")
                    
            except Exception as e:
                print(f"   ❌ Error creating {meal_type}: {e}")
    
    print(f"\n📈 Created {total_meals_created} meals with {total_calories} total calories")
    
    # Verify the dashboard shows varied bar heights
    print(f"\n🔍 Verifying dashboard shows varied bar heights...")
    
    try:
        response = requests.get(f'{BASE_URL}/get_weekly_dashboard/{user_id}')
        if response.status_code == 200:
            dashboard_data = response.json()
            weekly_stats = dashboard_data.get('weekly_dashboard', {})
            
            goal_percentage = weekly_stats.get('goal_percentage', 0)
            total_calories_consumed = weekly_stats.get('total_calories_consumed', 0)
            meals_consumed = weekly_stats.get('total_meals_consumed', 0)
            
            print(f"✅ Dashboard Results:")
            print(f"   🎯 Goal Progress: {goal_percentage}%")
            print(f"   🔥 Total Calories: {total_calories_consumed}")
            print(f"   🍽️ Meals: {meals_consumed}/21")
            
            # Show daily breakdown with expected bar heights
            daily_breakdown = weekly_stats.get('daily_breakdown', {})
            print(f"   📊 Daily Breakdown (with bar height percentages):")
            
            for day in days:
                if day in daily_breakdown:
                    data = daily_breakdown[day]
                    meals_consumed = data.get('meals_consumed', 0)
                    total_meals = data.get('total_meals', 3)
                    is_complete = data.get('is_complete', False)
                    calories = data.get('calories', 0)
                    
                    # Calculate bar height percentage
                    bar_height_percent = round((meals_consumed / total_meals) * 100)
                    
                    status_icon = "🟢" if is_complete else "🔵"
                    height_desc = "FULL" if bar_height_percent == 100 else f"{bar_height_percent}%"
                    
                    print(f"      {status_icon} {day}: {meals_consumed}/{total_meals} - Bar height: {height_desc}")
            
            print(f"\n📏 Expected Bar Heights:")
            print(f"   🔵 Sun: 2/3 = 67% height")
            print(f"   🔵 Mon: 1/3 = 33% height (SHORT)")
            print(f"   🔵 Tue: 1/3 = 33% height (SHORT)")
            print(f"   🔵 Wed: 2/3 = 67% height")
            print(f"   🔵 Thu: 2/3 = 67% height")
            print(f"   🟢 Fri: 3/3 = 100% height (FULL - GREEN)")
            print(f"   🔵 Sat: 2/3 = 67% height")
                
        else:
            print(f"❌ Failed to get dashboard: {response.text}")
            
    except Exception as e:
        print(f"❌ Error verifying dashboard: {e}")
    
    print(f"\n🎉 Varied demo data creation complete!")
    print(f"💡 The bars should now show different heights based on meal consumption.")
    print(f"📊 Monday and Tuesday should have noticeably shorter bars (1/3 meals)")
    print(f"🟢 Friday should be the only green bar (3/3 meals)")

if __name__ == "__main__":
    create_varied_demo_data()