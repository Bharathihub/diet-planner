#!/usr/bin/env python3
"""
Create demo data with exact calories to match first image: 4602/6537 kcal
"""

import sqlite3
import requests
from datetime import datetime, timedelta

BASE_URL = 'http://127.0.0.1:5000'

def create_exact_calorie_demo():
    """Create demo data with exact calories from first image"""
    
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
    
    # Target: 4602 calories total, 14 meals
    # Average per meal: 4602/14 = 329 calories per meal
    
    # Define meals with specific calories to reach 4602 total
    meal_data = [
        # Sunday (2 meals) - 658 calories
        {'day': 'Sunday', 'date': (week_start_sunday + timedelta(days=0)).strftime('%Y-%m-%d'), 'meal_type': 'morning', 'calories': 329},
        {'day': 'Sunday', 'date': (week_start_sunday + timedelta(days=0)).strftime('%Y-%m-%d'), 'meal_type': 'afternoon', 'calories': 329},
        
        # Monday (2 meals) - 658 calories  
        {'day': 'Monday', 'date': (week_start_sunday + timedelta(days=1)).strftime('%Y-%m-%d'), 'meal_type': 'morning', 'calories': 329},
        {'day': 'Monday', 'date': (week_start_sunday + timedelta(days=1)).strftime('%Y-%m-%d'), 'meal_type': 'afternoon', 'calories': 329},
        
        # Tuesday (2 meals) - 658 calories
        {'day': 'Tuesday', 'date': (week_start_sunday + timedelta(days=2)).strftime('%Y-%m-%d'), 'meal_type': 'morning', 'calories': 329},
        {'day': 'Tuesday', 'date': (week_start_sunday + timedelta(days=2)).strftime('%Y-%m-%d'), 'meal_type': 'afternoon', 'calories': 329},
        
        # Wednesday (3 meals) - 987 calories
        {'day': 'Wednesday', 'date': (week_start_sunday + timedelta(days=3)).strftime('%Y-%m-%d'), 'meal_type': 'morning', 'calories': 329},
        {'day': 'Wednesday', 'date': (week_start_sunday + timedelta(days=3)).strftime('%Y-%m-%d'), 'meal_type': 'afternoon', 'calories': 329},
        {'day': 'Wednesday', 'date': (week_start_sunday + timedelta(days=3)).strftime('%Y-%m-%d'), 'meal_type': 'dinner', 'calories': 329},
        
        # Thursday (1 meal) - 329 calories
        {'day': 'Thursday', 'date': (week_start_sunday + timedelta(days=4)).strftime('%Y-%m-%d'), 'meal_type': 'morning', 'calories': 329},
        
        # Friday (2 meals) - 658 calories
        {'day': 'Friday', 'date': (week_start_sunday + timedelta(days=5)).strftime('%Y-%m-%d'), 'meal_type': 'morning', 'calories': 329},
        {'day': 'Friday', 'date': (week_start_sunday + timedelta(days=5)).strftime('%Y-%m-%d'), 'meal_type': 'afternoon', 'calories': 329},
        
        # Saturday (2 meals) - 654 calories (adjusted to reach exactly 4602)
        {'day': 'Saturday', 'date': (week_start_sunday + timedelta(days=6)).strftime('%Y-%m-%d'), 'meal_type': 'morning', 'calories': 327},
        {'day': 'Saturday', 'date': (week_start_sunday + timedelta(days=6)).strftime('%Y-%m-%d'), 'meal_type': 'afternoon', 'calories': 327},
    ]
    
    # Total should be: 658+658+658+987+329+658+654 = 4602 calories
    
    print("📊 Creating demo data to match first image calories:")
    print("   Target: 4602 calories consumed, 14/21 meals (67%)")
    
    total_calories_created = 0
    total_meals_created = 0
    
    for meal in meal_data:
        # Create food items that sum to the target calories
        foods = [
            {'food': 'Mixed Meal', 'calories': meal['calories'], 'protein': 10, 'carbs': 50, 'fat': 8}
        ]
        
        try:
            response = requests.post(f'{BASE_URL}/mark_consumed_for_date', json={
                'user_id': user_id,
                'meal_type': meal['meal_type'],
                'date': meal['date'],
                'foods': foods
            })
            
            if response.status_code == 200:
                result = response.json()
                meal_display = meal['meal_type'].replace('morning', 'breakfast').replace('afternoon', 'lunch')
                print(f"   ✅ {meal['day']} {meal_display}: {meal['calories']} calories")
                total_calories_created += meal['calories']
                total_meals_created += 1
            else:
                print(f"   ❌ Failed {meal['day']} {meal['meal_type']}: {response.text}")
                
        except Exception as e:
            print(f"   ❌ Error {meal['day']} {meal['meal_type']}: {e}")
    
    print(f"\n📈 Created {total_meals_created} meals with {total_calories_created} total calories")
    
    # Verify the dashboard
    print(f"\n🔍 Verifying dashboard matches first image...")
    
    try:
        response = requests.get(f'{BASE_URL}/get_weekly_dashboard/{user_id}')
        if response.status_code == 200:
            dashboard_data = response.json()
            weekly_stats = dashboard_data.get('weekly_dashboard', {})
            
            goal_percentage = weekly_stats.get('goal_percentage', 0)
            total_calories = weekly_stats.get('total_calories_consumed', 0)
            meals_consumed = weekly_stats.get('total_meals_consumed', 0)
            target_calories = weekly_stats.get('target_calories', 14000)
            
            print(f"✅ Dashboard Results:")
            print(f"   🎯 Goal Progress: {goal_percentage}% (Target: 67%)")
            print(f"   🔥 Calories: {total_calories}/{target_calories} (Target: 4602/6537)")
            print(f"   🍽️ Meals: {meals_consumed}/21 (Target: 14/21)")
            
            # Check if we match the target
            calories_match = abs(total_calories - 4602) < 10  # Allow small variance
            percentage_match = goal_percentage == 67
            meals_match = meals_consumed == 14
            
            if calories_match and percentage_match and meals_match:
                print(f"\n🎉 SUCCESS! Dashboard matches the first image!")
                print(f"   ✅ 67% Weekly Goal")
                print(f"   ✅ ~4602 calories consumed")
                print(f"   ✅ 14/21 meals consumed")
            else:
                print(f"\n⚠️  Dashboard results:")
                print(f"   Calories match: {calories_match} ({total_calories} vs 4602)")
                print(f"   Percentage match: {percentage_match} ({goal_percentage}% vs 67%)")
                print(f"   Meals match: {meals_match} ({meals_consumed} vs 14)")
                
        else:
            print(f"❌ Failed to get dashboard: {response.text}")
            
    except Exception as e:
        print(f"❌ Error verifying dashboard: {e}")
    
    print(f"\n🚀 Demo data creation complete!")
    print(f"💡 Frontend should now show the exact dashboard from your first image.")

if __name__ == "__main__":
    create_exact_calorie_demo()