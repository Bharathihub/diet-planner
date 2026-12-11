#!/usr/bin/env python3
"""
Create exact demo data to match the first image:
67% Weekly Goal, 14/21 meals consumed
Sun(2/3), Mon(2/3), Tue(2/3), Wed(3/3), Thu(1/3), Fri(2/3), Sat(2/3)
"""

import sqlite3
import requests
from datetime import datetime, timedelta

BASE_URL = 'http://127.0.0.1:5000'

def create_exact_demo_data():
    """Create demo data that matches the first image exactly"""
    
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
    days_since_sunday = (today.weekday() + 1) % 7  # Monday = 0, Sunday = 6 -> Sunday = 0
    week_start_sunday = today - timedelta(days=days_since_sunday)
    
    # Define exact meal pattern from first image
    meal_pattern = {
        'Sunday': 2,    # 2/3 meals
        'Monday': 2,    # 2/3 meals  
        'Tuesday': 2,   # 2/3 meals
        'Wednesday': 3, # 3/3 meals (complete - green)
        'Thursday': 1,  # 1/3 meals
        'Friday': 2,    # 2/3 meals
        'Saturday': 2   # 2/3 meals
    }
    
    # Total: 14 meals out of 21 = 67%
    
    print("📊 Creating demo data to match first image:")
    print("   Target: 67% (14/21 meals)")
    print("   Pattern: Sun(2/3), Mon(2/3), Tue(2/3), Wed(3/3), Thu(1/3), Fri(2/3), Sat(2/3)")
    
    days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    total_meals_created = 0
    
    for i, day in enumerate(days):
        day_date = (week_start_sunday + timedelta(days=i)).strftime('%Y-%m-%d')
        meals_for_day = meal_pattern[day]
        
        print(f"\n📅 {day} ({day_date}): Creating {meals_for_day} meals")
        
        # Create meals based on pattern
        meal_types = ['morning', 'afternoon', 'dinner']
        
        for meal_idx in range(meals_for_day):
            meal_type = meal_types[meal_idx]
            
            # Different foods for variety
            foods_by_meal = {
                'morning': [
                    {'food': 'Oats', 'calories': 150, 'protein': 5, 'carbs': 30, 'fat': 3},
                    {'food': 'Banana', 'calories': 105, 'protein': 1, 'carbs': 27, 'fat': 0}
                ],
                'afternoon': [
                    {'food': 'Rice', 'calories': 200, 'protein': 4, 'carbs': 45, 'fat': 1},
                    {'food': 'Dal', 'calories': 120, 'protein': 8, 'carbs': 20, 'fat': 1}
                ],
                'dinner': [
                    {'food': 'Chapati', 'calories': 140, 'protein': 4, 'carbs': 28, 'fat': 2},
                    {'food': 'Vegetables', 'calories': 80, 'protein': 2, 'carbs': 15, 'fat': 1}
                ]
            }
            
            try:
                response = requests.post(f'{BASE_URL}/mark_consumed_for_date', json={
                    'user_id': user_id,
                    'meal_type': meal_type,
                    'date': day_date,
                    'foods': foods_by_meal[meal_type]
                })
                
                if response.status_code == 200:
                    result = response.json()
                    meal_display = meal_type.replace('morning', 'breakfast').replace('afternoon', 'lunch')
                    print(f"   ✅ {meal_display}: {result['total_calories']} calories")
                    total_meals_created += 1
                else:
                    print(f"   ❌ Failed to create {meal_type}: {response.text}")
                    
            except Exception as e:
                print(f"   ❌ Error creating {meal_type}: {e}")
    
    print(f"\n📈 Created {total_meals_created} meals total")
    
    # Verify the dashboard matches the target
    print(f"\n🔍 Verifying dashboard matches target...")
    
    try:
        response = requests.get(f'{BASE_URL}/get_weekly_dashboard/{user_id}')
        if response.status_code == 200:
            dashboard_data = response.json()
            weekly_stats = dashboard_data.get('weekly_dashboard', {})
            
            goal_percentage = weekly_stats.get('goal_percentage', 0)
            total_calories = weekly_stats.get('total_calories_consumed', 0)
            meals_consumed = weekly_stats.get('total_meals_consumed', 0)
            total_possible = weekly_stats.get('total_possible_meals', 21)
            
            print(f"✅ Dashboard Results:")
            print(f"   🎯 Goal Progress: {goal_percentage}% (Target: 67%)")
            print(f"   🔥 Total Calories: {total_calories}")
            print(f"   🍽️ Meals: {meals_consumed}/{total_possible} (Target: 14/21)")
            
            # Show daily breakdown
            daily_breakdown = weekly_stats.get('daily_breakdown', {})
            print(f"   📊 Daily Breakdown:")
            
            for day in days:
                if day in daily_breakdown:
                    data = daily_breakdown[day]
                    meals_consumed = data.get('meals_consumed', 0)
                    total_meals = data.get('total_meals', 3)
                    is_complete = data.get('is_complete', False)
                    calories = data.get('calories', 0)
                    
                    status_icon = "🟢" if is_complete else "🔵"
                    target_meals = meal_pattern[day]
                    match_icon = "✅" if meals_consumed == target_meals else "❌"
                    
                    print(f"      {status_icon} {match_icon} {day}: {meals_consumed}/{total_meals} (target: {target_meals}/3), {calories} cal")
            
            # Check if we hit the target
            if goal_percentage == 67 and meals_consumed == 14:
                print(f"\n🎉 SUCCESS! Dashboard matches the target image perfectly!")
                print(f"   ✅ 67% Weekly Goal")
                print(f"   ✅ 14/21 meals consumed")
                print(f"   ✅ Wednesday is the only complete day (green)")
            else:
                print(f"\n⚠️  Dashboard doesn't match target exactly:")
                print(f"   Expected: 67%, 14/21 meals")
                print(f"   Actual: {goal_percentage}%, {meals_consumed}/21 meals")
                
        else:
            print(f"❌ Failed to get dashboard: {response.text}")
            
    except Exception as e:
        print(f"❌ Error verifying dashboard: {e}")
    
    print(f"\n🚀 Demo data creation complete!")
    print(f"💡 The frontend should now show exactly what's in your first image.")

if __name__ == "__main__":
    create_exact_demo_data()