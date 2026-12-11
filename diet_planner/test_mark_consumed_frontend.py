#!/usr/bin/env python3
"""
Test the mark consumed functionality from frontend perspective
"""

import requests
import json
from datetime import datetime, timedelta

BASE_URL = 'http://127.0.0.1:5000'

def test_mark_consumed_frontend():
    """Test mark consumed functionality as frontend would use it"""
    
    user_id = 1
    today = datetime.now()
    
    # Test marking a meal for today
    test_date = today.strftime('%Y-%m-%d')
    
    print(f"🧪 Testing mark consumed functionality for date: {test_date}")
    
    # Test foods data (as frontend would send)
    test_foods = [
        {'food': 'Oats', 'calories': 150, 'protein': 5, 'carbs': 30, 'fat': 3},
        {'food': 'Banana', 'calories': 105, 'protein': 1, 'carbs': 27, 'fat': 0},
        {'food': 'Milk', 'calories': 80, 'protein': 3, 'carbs': 12, 'fat': 3}
    ]
    
    # Test marking breakfast as consumed
    print("\n1️⃣ Testing mark breakfast as consumed...")
    try:
        response = requests.post(f'{BASE_URL}/mark_consumed_for_date', json={
            'user_id': user_id,
            'meal_type': 'morning',  # Frontend sends 'morning' for breakfast
            'date': test_date,
            'foods': test_foods
        })
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Success: {result['message']}")
            print(f"   Consumed: {result['consumed']}")
            if 'total_calories' in result:
                print(f"   Total calories: {result['total_calories']}")
        else:
            print(f"❌ Failed: {response.text}")
            
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test getting consumption status
    print("\n2️⃣ Testing get consumption status...")
    try:
        response = requests.get(f'{BASE_URL}/get_consumption_status/{user_id}')
        if response.status_code == 200:
            consumption_data = response.json()
            consumption_status = consumption_data.get('consumption_status', {})
            print(f"✅ Consumption status loaded")
            
            # Check if today's breakfast is marked
            if test_date in consumption_status:
                if 'morning' in consumption_status[test_date]:
                    print(f"   ✅ Today's breakfast is marked as consumed")
                else:
                    print(f"   ❌ Today's breakfast not found in consumption status")
            else:
                print(f"   ❌ Today's date not found in consumption status")
                
            print(f"   📊 Total dates with consumption: {len(consumption_status)}")
            
        else:
            print(f"❌ Failed to get consumption status: {response.text}")
            
    except Exception as e:
        print(f"❌ Error getting consumption status: {e}")
    
    # Test day completion status
    print("\n3️⃣ Testing day completion status...")
    try:
        response = requests.get(f'{BASE_URL}/get_day_completion_status/{user_id}')
        if response.status_code == 200:
            completion_data = response.json()
            day_completion = completion_data.get('day_completion', {})
            print(f"✅ Day completion status loaded")
            
            if test_date in day_completion:
                completion_info = day_completion[test_date]
                print(f"   📅 Today's status:")
                print(f"      Complete: {completion_info.get('is_complete', False)}")
                print(f"      Consumed meals: {completion_info.get('consumed_meals', 0)}")
                print(f"      Total foods: {completion_info.get('total_foods', 0)}")
            else:
                print(f"   ❌ Today's completion status not found")
                
        else:
            print(f"❌ Failed to get day completion: {response.text}")
            
    except Exception as e:
        print(f"❌ Error getting day completion: {e}")
    
    # Test weekly dashboard
    print("\n4️⃣ Testing weekly dashboard...")
    try:
        response = requests.get(f'{BASE_URL}/get_weekly_dashboard/{user_id}')
        if response.status_code == 200:
            dashboard_data = response.json()
            weekly_stats = dashboard_data.get('weekly_dashboard', {})
            print(f"✅ Weekly dashboard loaded")
            print(f"   📈 Goal percentage: {weekly_stats.get('goal_percentage', 0)}%")
            print(f"   🔥 Total calories: {weekly_stats.get('total_calories_consumed', 0)}")
            print(f"   🍽️ Meals: {weekly_stats.get('total_meals_consumed', 0)}/{weekly_stats.get('total_possible_meals', 21)}")
            
            # Show daily breakdown
            daily_breakdown = weekly_stats.get('daily_breakdown', {})
            print(f"   📊 Daily breakdown:")
            for day, data in daily_breakdown.items():
                status = "✅" if data.get('is_complete', False) else "⏳"
                print(f"      {status} {day}: {data.get('meals_consumed', 0)}/3 meals, {data.get('calories', 0)} cal")
                
        else:
            print(f"❌ Failed to get weekly dashboard: {response.text}")
            
    except Exception as e:
        print(f"❌ Error getting weekly dashboard: {e}")
    
    # Test toggle functionality (mark as not consumed)
    print("\n5️⃣ Testing toggle functionality (mark as not consumed)...")
    try:
        response = requests.post(f'{BASE_URL}/mark_consumed_for_date', json={
            'user_id': user_id,
            'meal_type': 'morning',
            'date': test_date,
            'foods': test_foods
        })
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Toggle success: {result['message']}")
            print(f"   Consumed: {result['consumed']}")
        else:
            print(f"❌ Toggle failed: {response.text}")
            
    except Exception as e:
        print(f"❌ Toggle error: {e}")
    
    print("\n🎯 Frontend mark consumed test complete!")
    print("💡 The functionality should now work properly in the browser.")

if __name__ == "__main__":
    test_mark_consumed_frontend()