#!/usr/bin/env python3
"""
Test the API directly to confirm it's working correctly
"""

import requests
import json

BASE_URL = 'http://127.0.0.1:5000'

def test_api_direct():
    """Test the API endpoints directly"""
    
    user_id = 1
    
    print("🔍 Testing API endpoints directly...")
    
    # Test weekly dashboard
    try:
        response = requests.get(f'{BASE_URL}/get_weekly_dashboard/{user_id}')
        if response.status_code == 200:
            data = response.json()['weekly_dashboard']
            
            print(f"✅ Weekly Dashboard API Response:")
            print(f"   🎯 Goal: {data['goal_percentage']}%")
            print(f"   🔥 Calories: {data['total_calories_consumed']}/{data['target_calories']}")
            print(f"   🍽️ Meals: {data['total_meals_consumed']}/{data['total_possible_meals']}")
            
            print(f"   📊 Daily Breakdown:")
            for day, info in data['daily_breakdown'].items():
                meals = info['meals_consumed']
                complete = "🟢" if info['is_complete'] else "🔵"
                print(f"      {complete} {day}: {meals}/3")
            
            # Check if data is correct
            if (data['goal_percentage'] == 62 and 
                data['total_calories_consumed'] == 4410.0 and 
                data['total_meals_consumed'] == 13):
                print(f"\n🎉 API is working correctly!")
                print(f"✅ Backend data is fixed")
            else:
                print(f"\n❌ API data doesn't match expected values")
                
        else:
            print(f"❌ API failed: {response.text}")
            
    except Exception as e:
        print(f"❌ API error: {e}")
    
    # Test consumption status
    try:
        response = requests.get(f'{BASE_URL}/get_consumption_status/{user_id}')
        if response.status_code == 200:
            data = response.json()['consumption_status']
            print(f"\n✅ Consumption Status API:")
            print(f"   📅 Days with data: {len(data)}")
            for date, meals in data.items():
                print(f"      {date}: {list(meals.keys())}")
        else:
            print(f"❌ Consumption status failed: {response.text}")
            
    except Exception as e:
        print(f"❌ Consumption status error: {e}")
    
    print(f"\n💡 Frontend Instructions:")
    print(f"   1. Open browser to http://localhost:3005")
    print(f"   2. Clear browser cache (Ctrl+Shift+Delete)")
    print(f"   3. Hard refresh (Ctrl+F5)")
    print(f"   4. Login and navigate to Weekly Progress")
    print(f"   5. You should see: 62%, 4410/6537 calories, 13/21 meals")
    print(f"   6. Bars should show varied heights with only Friday green")

if __name__ == "__main__":
    test_api_direct()