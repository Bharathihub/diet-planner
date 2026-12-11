#!/usr/bin/env python3
"""
Test the mark consumed button functionality specifically
"""

import requests
import json
from datetime import datetime, timedelta

BASE_URL = "http://localhost:5000"

def test_mark_consumed_button():
    """Test mark consumed button for different days"""
    
    print("🎯 Testing Mark Consumed Button for All Days")
    print("=" * 60)
    
    user_id = 1
    
    # Test for each day of the week
    days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    
    # Sample foods
    sample_foods = [
        {"food": "Oats", "calories": 150, "protein": 5, "carbs": 27, "fat": 3},
        {"food": "Banana", "calories": 105, "protein": 1.3, "carbs": 27, "fat": 0.3}
    ]
    
    for i, day in enumerate(days):
        print(f"\n📅 Testing {day}:")
        
        # Calculate date for this day (assuming current week)
        today = datetime.now()
        day_offset = i - today.weekday() - 1  # Adjust for Sunday start
        if day_offset > 0:
            day_offset -= 7
        day_date = (today + timedelta(days=day_offset)).strftime('%Y-%m-%d')
        
        print(f"   Date: {day_date}")
        
        # Test marking breakfast as consumed
        mark_data = {
            "user_id": user_id,
            "meal_type": "breakfast",
            "date": day_date,
            "foods": sample_foods
        }
        
        try:
            response = requests.post(f"{BASE_URL}/mark_consumed_for_date", json=mark_data)
            
            if response.status_code == 200:
                result = response.json()
                print(f"   ✅ Mark breakfast: {result['message']}")
                print(f"   📊 Consumed: {result.get('consumed', False)}")
                print(f"   🔥 Calories: {result.get('total_calories', 0)}")
                
                # Test toggle (mark as not consumed)
                response2 = requests.post(f"{BASE_URL}/mark_consumed_for_date", json=mark_data)
                if response2.status_code == 200:
                    result2 = response2.json()
                    print(f"   🔄 Toggle: {result2['message']}")
                    print(f"   📊 Consumed: {result2.get('consumed', False)}")
                
            else:
                print(f"   ❌ Error: {response.status_code}")
                
        except Exception as e:
            print(f"   ❌ Request failed: {e}")
    
    # Test consumption status for all days
    print(f"\n📊 Getting consumption status for all days...")
    
    try:
        response = requests.get(f"{BASE_URL}/get_consumption_status/{user_id}")
        
        if response.status_code == 200:
            result = response.json()
            consumption_status = result.get('consumption_status', {})
            
            print(f"   Consumption Status:")
            for date, meals in consumption_status.items():
                print(f"   📅 {date}: {list(meals.keys())}")
            
        else:
            print(f"   ❌ Error: {response.status_code}")
            
    except Exception as e:
        print(f"   ❌ Request failed: {e}")
    
    print(f"\n🎉 Mark Consumed Button Test Complete!")
    print(f"\n📋 **FRONTEND INTEGRATION:**")
    print(f"✅ Button should work for any selected day")
    print(f"✅ Button text should toggle: 'Mark as Consumed' ↔ 'Mark as Not Consumed'")
    print(f"✅ Button color should change when consumed")
    print(f"✅ Day buttons should turn green when 2+ meals consumed")
    print(f"✅ Weekly dashboard should update with consumption data")

if __name__ == "__main__":
    test_mark_consumed_button()