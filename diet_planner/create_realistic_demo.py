#!/usr/bin/env python3
"""
Create realistic demo data with proper calorie amounts and varied meal consumption
Target: Around 4000-5000 calories total, varied bar heights
"""

import sqlite3
import requests
from datetime import datetime, timedelta

BASE_URL = 'http://127.0.0.1:5000'

def create_realistic_demo():
    """Create realistic demo data with proper calories and meal counts"""
    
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
    
    # Realistic meal pattern with proper calorie amounts
    # Target: ~4500 calories total across the week
    meal_data = [
        # Sunday: 2 meals (breakfast + lunch) = ~650 calories
        {'day': 'Sunday', 'date': (week_start_sunday + timedelta(days=0)).strftime('%Y-%m-%d'), 
         'meal_type': 'morning', 'calories': 320},
        {'day': 'Sunday', 'date': (week_start_sunday + timedelta(days=0)).strftime('%Y-%m-%d'), 
         'meal_type': 'afternoon', 'calories': 330},
        
        # Monday: 1 meal (breakfast only) = ~300 calories
        {'day': 'Monday', 'date': (week_start_sunday + timedelta(days=1)).strftime('%Y-%m-%d'), 
         'meal_type': 'morning', 'calories': 300},
        
        # Tuesday: 1 meal (breakfast only) = ~310 calories
        {'day': 'Tuesday', 'date': (week_start_sunday + timedelta(days=2)).strftime('%Y-%m-%d'), 
         'meal_type': 'morning', 'calories': 310},
        
        # Wednesday: 2 meals (breakfast + lunch) = ~680 calories
        {'day': 'Wednesday', 'date': (week_start_sunday + timedelta(days=3)).strftime('%Y-%m-%d'), 
         'meal_type': 'morning', 'calories': 340},
        {'day': 'Wednesday', 'date': (week_start_sunday + timedelta(days=3)).strftime('%Y-%m-%d'), 
         'meal_type': 'afternoon', 'calories': 340},
        
        # Thursday: 2 meals (breakfast + lunch) = ~700 calories
        {'day': 'Thursday', 'date': (week_start_sunday + timedelta(days=4)).strftime('%Y-%m-%d'), 
         'meal_type': 'morning', 'calories': 350},
        {'day': 'Thursday', 'date': (week_start_sunday + timedelta(days=4)).strftime('%Y-%m-%d'), 
         'meal_type': 'afternoon', 'calories': 350},
        
        # Friday: 3 meals (all meals) = ~1050 calories
        {'day': 'Friday', 'date': (week_start_sunday + timedelta(days=5)).strftime('%Y-%m-%d'), 
         'meal_type': 'morning', 'calories': 350},
        {'day': 'Friday', 'date': (week_start_sunday + timedelta(days=5)).strftime('%Y-%m-%d'), 
         'meal_type': 'afternoon', 'calories': 350},
        {'day': 'Friday', 'date': (week_start_sunday + timedelta(days=5)).strftime('%Y-%m-%d'), 
         'meal_type': 'dinner', 'calories': 350},
        
        # Saturday: 2 meals (breakfast + lunch) = ~720 calories
        {'day': 'Saturday', 'date': (week_start_sunday + timedelta(days=6)).strftime('%Y-%m-%d'), 
         'meal_type': 'morning', 'calories': 360},
        {'day': 'Saturday', 'date': (week_start_sunday + timedelta(days=6)).strftime('%Y-%m-%d'), 
         'meal_type': 'afternoon', 'calories': 360},
    ]
    
    # Total: 13 meals, ~4510 calories
    
    print("📊 Creating realistic demo data:")
    print("   Target: ~4500 calories, 13/21 meals (62%)")
    print("   Pattern: Sun(2/3), Mon(1/3), Tue(1/3), Wed(2/3), Thu(2/3), Fri(3/3), Sat(2/3)")
    
    total_calories_expected = 0
    total_meals_expected = 0
    
    for meal in meal_data:
        # Create realistic food for each meal
        foods = [
            {'food': f'{meal["day"]} {meal["meal_type"]} meal', 
             'calories': meal['calories'], 'protein': 15, 'carbs': 45, 'fat': 12}
        ]
        
        try:
            response = requests.post(f'{BASE_URL}/mark_consumed_for_date', json={
                'user_id': user_id,
                'meal_type': meal['meal_type'],
                'date': meal['date'],
                'foods': foods
            })
            
            if response.status_code == 200:
                meal_display = meal['meal_type'].replace('morning', 'breakfast').replace('afternoon', 'lunch')
                print(f"   ✅ {meal['day']} {meal_display}: {meal['calories']} calories")
                total_calories_expected += meal['calories']
                total_meals_expected += 1
            else:
                print(f"   ❌ Failed {meal['day']} {meal['meal_type']}: {response.text}")
                
        except Exception as e:
            print(f"   ❌ Error {meal['day']} {meal['meal_type']}: {e}")
    
    print(f"\n📈 Expected totals: {total_meals_expected} meals, {total_calories_expected} calories")
    
    # Verify the dashboard
    print(f"\n🔍 Verifying realistic dashboard...")
    
    try:
        response = requests.get(f'{BASE_URL}/get_weekly_dashboard/{user_id}')
        if response.status_code == 200:
            dashboard_data = response.json()
            weekly_stats = dashboard_data.get('weekly_dashboard', {})
            
            goal_percentage = weekly_stats.get('goal_percentage', 0)
            total_calories = weekly_stats.get('total_calories_consumed', 0)
            meals_consumed = weekly_stats.get('total_meals_consumed', 0)
            target_calories = weekly_stats.get('target_calories', 6537)
            
            print(f"✅ Dashboard Results:")
            print(f"   🎯 Goal Progress: {goal_percentage}% (Expected: 62%)")
            print(f"   🔥 Calories: {total_calories}/{target_calories} (Expected: ~{total_calories_expected}/6537)")
            print(f"   🍽️ Meals: {meals_consumed}/21 (Expected: {total_meals_expected}/21)")
            
            # Check daily breakdown
            daily_breakdown = weekly_stats.get('daily_breakdown', {})
            print(f"   📊 Daily Breakdown:")
            
            expected_pattern = {
                'Sunday': 2, 'Monday': 1, 'Tuesday': 1, 'Wednesday': 2,
                'Thursday': 2, 'Friday': 3, 'Saturday': 2
            }
            
            all_correct = True
            for day, expected_meals in expected_pattern.items():
                if day in daily_breakdown:
                    data = daily_breakdown[day]
                    actual_meals = data.get('meals_consumed', 0)
                    is_complete = data.get('is_complete', False)
                    calories = data.get('calories', 0)
                    
                    if actual_meals == expected_meals and actual_meals <= 3:
                        status_icon = "✅"
                        complete_icon = "🟢" if is_complete else "🔵"
                        height_desc = "FULL" if actual_meals == 3 else ("MEDIUM" if actual_meals == 2 else "SHORT")
                        print(f"      {status_icon} {complete_icon} {day}: {actual_meals}/3 ({height_desc}) - {calories} cal")
                    else:
                        print(f"      ❌ {day}: {actual_meals}/3 (Expected: {expected_meals}) - WRONG")
                        all_correct = False
            
            # Check if calories are reasonable
            calories_reasonable = 4000 <= total_calories <= 6000
            
            if all_correct and calories_reasonable and meals_consumed == total_meals_expected:
                print(f"\n🎉 SUCCESS! Realistic dashboard created!")
                print(f"   ✅ Proper meal counts (max 3/3)")
                print(f"   ✅ Reasonable calorie amounts")
                print(f"   ✅ Varied bar heights:")
                print(f"       📏 Mon, Tue: 1/3 (SHORT bars)")
                print(f"       📏 Sun, Wed, Thu, Sat: 2/3 (MEDIUM bars)")
                print(f"       📏 Fri: 3/3 (FULL GREEN bar)")
            else:
                print(f"\n⚠️  Issues found:")
                if not all_correct:
                    print(f"   ❌ Meal counts incorrect")
                if not calories_reasonable:
                    print(f"   ❌ Calories unreasonable: {total_calories}")
                if meals_consumed != total_meals_expected:
                    print(f"   ❌ Total meals mismatch: {meals_consumed} vs {total_meals_expected}")
                
        else:
            print(f"❌ Failed to get dashboard: {response.text}")
            
    except Exception as e:
        print(f"❌ Error verifying dashboard: {e}")
    
    print(f"\n🚀 Realistic demo creation complete!")

if __name__ == "__main__":
    create_realistic_demo()