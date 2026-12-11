#!/usr/bin/env python3
"""
Test the mark consumed API directly
"""

import requests
import json

BASE_URL = 'http://127.0.0.1:5000'

def test_mark_consumed():
    """Test marking a meal as consumed"""
    
    print("🧪 Testing Mark Consumed API")
    print("=" * 40)
    
    # Test data
    user_id = 1
    meal_type = 'morning'  # breakfast
    date = '2026-01-05'  # Monday
    foods = [
        {'food': 'Test Food', 'calories': 300, 'protein': 10, 'carbs': 40, 'fat': 8}
    ]
    
    print(f"📅 Testing: {date} {meal_type}")
    
    # First, get current dashboard state
    print(f"\n🔍 Current dashboard state:")
    response = requests.get(f'{BASE_URL}/get_weekly_dashboard/{user_id}')
    if response.status_code == 200:
        data = response.json()['weekly_dashboard']
        monday_data = data['daily_breakdown']['Monday']
        print(f"   Monday: {monday_data['meals_consumed']}/3 meals")
        print(f"   Goal: {data['goal_percentage']}%")
    
    # Mark as consumed
    print(f"\n✅ Marking {meal_type} as consumed...")
    response = requests.post(f'{BASE_URL}/mark_consumed_for_date', json={
        'user_id': user_id,
        'meal_type': meal_type,
        'date': date,
        'foods': foods
    })
    
    if response.status_code == 200:
        result = response.json()
        print(f"   ✅ {result['message']}")
        print(f"   Consumed: {result['consumed']}")
    else:
        print(f"   ❌ Failed: {response.text}")
        return
    
    # Check dashboard again
    print(f"\n🔍 Updated dashboard state:")
    response = requests.get(f'{BASE_URL}/get_weekly_dashboard/{user_id}')
    if response.status_code == 200:
        data = response.json()['weekly_dashboard']
        monday_data = data['daily_breakdown']['Monday']
        print(f"   Monday: {monday_data['meals_consumed']}/3 meals")
        print(f"   Goal: {data['goal_percentage']}%")
        print(f"   Total meals: {data['total_meals_consumed']}/21")
    
    print(f"\n🎉 Test completed!")

if __name__ == "__main__":
    test_mark_consumed()