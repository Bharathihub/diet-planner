#!/usr/bin/env python3
"""
Test the meal count fix - should never show more than 3/3 meals per day
"""

import sqlite3
import requests
from datetime import datetime, timedelta

BASE_URL = 'http://127.0.0.1:5000'

def test_meal_count_fix():
    """Test that meal counts are correct (max 3/3 per day)"""
    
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
    
    print("📊 Testing meal count fix:")
    print("   Each day should show maximum 3/3 meals (breakfast, lunch, dinner)")
    print("   Even if each meal has multiple food items")
    
    # Test pattern: Mark all 3 meals for some days
    test_days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday']
    days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    
    for i, day in enumerate(test_days):
        day_date = (week_start_sunday + timedelta(days=i)).strftime('%Y-%m-%d')
        
        print(f"\n📅 {day} ({day_date}): Marking all 3 meals")
        
        # Mark breakfast (with multiple food items)
        breakfast_foods = [
            {'food': 'Oats', 'calories': 150, 'protein': 5, 'carbs': 30, 'fat': 3},
            {'food': 'Banana', 'calories': 105, 'protein': 1, 'carbs': 27, 'fat': 0},
            {'food': 'Milk', 'calories': 80, 'protein': 3, 'carbs': 12, 'fat': 3}
        ]
        
        # Mark lunch (with multiple food items)
        lunch_foods = [
            {'food': 'Rice', 'calories': 200, 'protein': 4, 'carbs': 45, 'fat': 1},
            {'food': 'Dal', 'calories': 120, 'protein': 8, 'carbs': 20, 'fat': 1},
            {'food': 'Vegetables', 'calories': 80, 'protein': 2, 'carbs': 15, 'fat': 1}
        ]
        
        # Mark dinner (with multiple food items)
        dinner_foods = [
            {'food': 'Chapati', 'calories': 140, 'protein': 4, 'carbs': 28, 'fat': 2},
            {'food': 'Curry', 'calories': 160, 'protein': 6, 'carbs': 20, 'fat': 8},
            {'food': 'Salad', 'calories': 50, 'protein': 2, 'carbs': 10, 'fat': 1}
        ]
        
        # Mark each meal
        for meal_type, foods in [('morning', breakfast_foods), ('afternoon', lunch_foods), ('dinner', dinner_foods)]:
            try:
                response = requests.post(f'{BASE_URL}/mark_consumed_for_date', json={
                    'user_id': user_id,
                    'meal_type': meal_type,
                    'date': day_date,
                    'foods': foods
                })
                
                if response.status_code == 200:
                    meal_display = meal_type.replace('morning', 'breakfast').replace('afternoon', 'lunch')
                    total_foods = len(foods)
                    print(f"   ✅ {meal_display}: {total_foods} food items marked")
                else:
                    print(f"   ❌ Failed {meal_type}: {response.text}")
                    
            except Exception as e:
                print(f"   ❌ Error {meal_type}: {e}")
    
    # Verify the dashboard shows correct meal counts
    print(f"\n🔍 Verifying meal counts are correct...")
    
    try:
        response = requests.get(f'{BASE_URL}/get_weekly_dashboard/{user_id}')
        if response.status_code == 200:
            dashboard_data = response.json()
            weekly_stats = dashboard_data.get('weekly_dashboard', {})
            daily_breakdown = weekly_stats.get('daily_breakdown', {})
            
            print(f"📊 Meal Count Verification:")
            
            all_correct = True
            for day in days:
                if day in daily_breakdown:
                    data = daily_breakdown[day]
                    meals_consumed = data.get('meals_consumed', 0)
                    total_meals = data.get('total_meals', 3)
                    is_complete = data.get('is_complete', False)
                    
                    # Check if meal count is valid (0-3)
                    if meals_consumed > 3:
                        print(f"   ❌ {day}: {meals_consumed}/{total_meals} - ERROR: More than 3 meals!")
                        all_correct = False
                    else:
                        status_icon = "✅" if meals_consumed <= 3 else "❌"
                        complete_icon = "🟢" if is_complete else "🔵"
                        print(f"   {status_icon} {complete_icon} {day}: {meals_consumed}/{total_meals} - CORRECT")
            
            if all_correct:
                print(f"\n🎉 SUCCESS! All meal counts are correct (max 3/3)")
                print(f"   ✅ No more 4/3, 5/3 issues")
                print(f"   ✅ Each day shows proper meal count")
            else:
                print(f"\n❌ FAILED! Some days still show incorrect meal counts")
                
        else:
            print(f"❌ Failed to get dashboard: {response.text}")
            
    except Exception as e:
        print(f"❌ Error verifying: {e}")
    
    print(f"\n🚀 Meal count fix test complete!")

if __name__ == "__main__":
    test_meal_count_fix()