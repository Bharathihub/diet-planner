#!/usr/bin/env python3
"""
Complete reset of the database and create fresh demo data
"""

import sqlite3
import requests
from datetime import datetime, timedelta

BASE_URL = 'http://127.0.0.1:5000'

def complete_reset():
    """Completely reset database and create fresh demo data"""
    
    print("🔄 COMPLETE DATABASE RESET")
    print("=" * 50)
    
    # Delete ALL consumption data for ALL users
    conn = sqlite3.connect('diet_planner.db')
    cursor = conn.cursor()
    
    print("🗑️ Deleting ALL consumption data...")
    cursor.execute('DELETE FROM consumption_log')
    
    # Check if user 1 exists, if not create it
    cursor.execute('SELECT id FROM users WHERE id = 1')
    user = cursor.fetchone()
    
    if not user:
        print("👤 Creating user 1...")
        cursor.execute('''
            INSERT INTO users (id, name, age, weight, height, health_conditions, diet_preference, password)
            VALUES (1, 'demo', 25, 70, 170, 'normal', 'veg', 'demo123')
        ''')
    
    conn.commit()
    conn.close()
    
    print("✅ Database reset complete")
    
    # Create fresh demo data
    print("\n📊 Creating fresh demo data...")
    
    user_id = 1
    today = datetime.now()
    days_since_sunday = (today.weekday() + 1) % 7
    week_start_sunday = today - timedelta(days=days_since_sunday)
    
    # Simple pattern: Sun(1), Mon(2), Tue(1), Wed(2), Thu(3), Fri(2), Sat(1)
    # Total: 12 meals = 57%
    meal_pattern = {
        'Sunday': ['morning'],  # 1/3
        'Monday': ['morning', 'afternoon'],  # 2/3
        'Tuesday': ['morning'],  # 1/3
        'Wednesday': ['morning', 'afternoon'],  # 2/3
        'Thursday': ['morning', 'afternoon', 'dinner'],  # 3/3 (complete)
        'Friday': ['morning', 'afternoon'],  # 2/3
        'Saturday': ['morning']  # 1/3
    }
    
    days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    
    for i, day in enumerate(days):
        day_date = (week_start_sunday + timedelta(days=i)).strftime('%Y-%m-%d')
        meals_to_mark = meal_pattern.get(day, [])
        
        print(f"📅 {day}: Marking {len(meals_to_mark)} meals")
        
        for meal_type in meals_to_mark:
            # Simple food with reasonable calories
            foods = [
                {'food': f'{day} {meal_type}', 'calories': 400, 'protein': 15, 'carbs': 50, 'fat': 10}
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
                else:
                    print(f"   ❌ Failed {meal_type}: {response.text}")
                    
            except Exception as e:
                print(f"   ❌ Error {meal_type}: {e}")
    
    # Test the API immediately
    print(f"\n🔍 Testing API immediately...")
    
    try:
        response = requests.get(f'{BASE_URL}/get_weekly_dashboard/{user_id}')
        if response.status_code == 200:
            data = response.json()['weekly_dashboard']
            
            print(f"✅ Fresh API Response:")
            print(f"   🎯 Goal: {data['goal_percentage']}%")
            print(f"   🔥 Calories: {data['total_calories_consumed']}/{data['target_calories']}")
            print(f"   🍽️ Meals: {data['total_meals_consumed']}/{data['total_possible_meals']}")
            
            print(f"   📊 Daily Breakdown:")
            for day in days:
                if day in data['daily_breakdown']:
                    info = data['daily_breakdown'][day]
                    meals = info['meals_consumed']
                    complete = "🟢" if info['is_complete'] else "🔵"
                    height = "FULL" if meals == 3 else ("MEDIUM" if meals == 2 else "SHORT")
                    print(f"      {complete} {day}: {meals}/3 ({height})")
            
            print(f"\n🎉 Fresh data created successfully!")
            print(f"💡 Now refresh the frontend (Ctrl+F5) and you should see:")
            print(f"   - {data['goal_percentage']}% Weekly Goal")
            print(f"   - {data['total_calories_consumed']}/{data['target_calories']} calories")
            print(f"   - {data['total_meals_consumed']}/21 meals")
            print(f"   - Varied bar heights with only Thursday green")
                
        else:
            print(f"❌ API failed: {response.text}")
            
    except Exception as e:
        print(f"❌ API error: {e}")

if __name__ == "__main__":
    complete_reset()