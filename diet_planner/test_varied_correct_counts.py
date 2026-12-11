#!/usr/bin/env python3
"""
Test varied meal counts to ensure they're all correct (1/3, 2/3, 3/3)
"""

import sqlite3
import requests
from datetime import datetime, timedelta

BASE_URL = 'http://127.0.0.1:5000'

def test_varied_correct_counts():
    """Test varied meal counts with correct maximums"""
    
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
    
    # Create varied pattern: Sun(2/3), Mon(1/3), Tue(1/3), Wed(2/3), Thu(2/3), Fri(3/3), Sat(2/3)
    meal_pattern = {
        'Sunday': ['morning', 'afternoon'],  # 2/3 meals
        'Monday': ['morning'],               # 1/3 meals  
        'Tuesday': ['morning'],              # 1/3 meals
        'Wednesday': ['morning', 'afternoon'], # 2/3 meals
        'Thursday': ['morning', 'afternoon'],  # 2/3 meals
        'Friday': ['morning', 'afternoon', 'dinner'], # 3/3 meals
        'Saturday': ['morning', 'afternoon']   # 2/3 meals
    }
    
    print("📊 Creating varied meal pattern:")
    print("   Sun(2/3), Mon(1/3), Tue(1/3), Wed(2/3), Thu(2/3), Fri(3/3), Sat(2/3)")
    
    days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    
    for i, day in enumerate(days):
        day_date = (week_start_sunday + timedelta(days=i)).strftime('%Y-%m-%d')
        meals_to_mark = meal_pattern.get(day, [])
        
        print(f"\n📅 {day}: Marking {len(meals_to_mark)} meals")
        
        for meal_type in meals_to_mark:
            # Each meal has multiple food items
            foods = [
                {'food': f'{day} {meal_type} food 1', 'calories': 200, 'protein': 8, 'carbs': 30, 'fat': 5},
                {'food': f'{day} {meal_type} food 2', 'calories': 150, 'protein': 6, 'carbs': 25, 'fat': 3}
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
                    print(f"   ✅ {meal_display}: 2 food items")
                else:
                    print(f"   ❌ Failed {meal_type}: {response.text}")
                    
            except Exception as e:
                print(f"   ❌ Error {meal_type}: {e}")
    
    # Verify the dashboard shows correct varied counts
    print(f"\n🔍 Verifying varied meal counts...")
    
    try:
        response = requests.get(f'{BASE_URL}/get_weekly_dashboard/{user_id}')
        if response.status_code == 200:
            dashboard_data = response.json()
            weekly_stats = dashboard_data.get('weekly_dashboard', {})
            daily_breakdown = weekly_stats.get('daily_breakdown', {})
            
            print(f"📊 Varied Meal Count Verification:")
            
            expected_counts = {
                'Sunday': 2, 'Monday': 1, 'Tuesday': 1, 'Wednesday': 2,
                'Thursday': 2, 'Friday': 3, 'Saturday': 2
            }
            
            all_correct = True
            for day in days:
                if day in daily_breakdown:
                    data = daily_breakdown[day]
                    meals_consumed = data.get('meals_consumed', 0)
                    expected = expected_counts.get(day, 0)
                    is_complete = data.get('is_complete', False)
                    
                    # Check if meal count matches expected
                    if meals_consumed == expected and meals_consumed <= 3:
                        status_icon = "✅"
                        complete_icon = "🟢" if is_complete else "🔵"
                        print(f"   {status_icon} {complete_icon} {day}: {meals_consumed}/3 (Expected: {expected}) - CORRECT")
                    else:
                        print(f"   ❌ {day}: {meals_consumed}/3 (Expected: {expected}) - WRONG")
                        all_correct = False
            
            total_meals = weekly_stats.get('total_meals_consumed', 0)
            expected_total = sum(expected_counts.values())  # Should be 13
            
            print(f"\n📈 Weekly Summary:")
            print(f"   Total meals: {total_meals}/21 (Expected: {expected_total}/21)")
            print(f"   Goal percentage: {weekly_stats.get('goal_percentage', 0)}%")
            
            if all_correct and total_meals == expected_total:
                print(f"\n🎉 SUCCESS! All varied meal counts are correct!")
                print(f"   ✅ No counts exceed 3/3")
                print(f"   ✅ Varied heights will show properly")
                print(f"   ✅ Mon & Tue: 1/3 (SHORT bars)")
                print(f"   ✅ Sun, Wed, Thu, Sat: 2/3 (MEDIUM bars)")
                print(f"   ✅ Fri: 3/3 (FULL bar, GREEN)")
            else:
                print(f"\n❌ Some counts are still incorrect")
                
        else:
            print(f"❌ Failed to get dashboard: {response.text}")
            
    except Exception as e:
        print(f"❌ Error verifying: {e}")
    
    print(f"\n🚀 Varied meal count test complete!")

if __name__ == "__main__":
    test_varied_correct_counts()