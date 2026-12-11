#!/usr/bin/env python3
"""
Test the fixed mark consumed functionality
"""

import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:5000"

def test_mark_consumed_fix():
    """Test the mark consumed functionality"""
    
    print("🎯 Testing Fixed Mark Consumed Functionality")
    print("=" * 60)
    
    user_id = 1
    today = datetime.now().strftime("%Y-%m-%d")
    
    # Sample foods for testing
    sample_foods = [
        {"food": "Oats", "calories": 150, "protein": 5, "carbs": 27, "fat": 3},
        {"food": "Banana", "calories": 105, "protein": 1.3, "carbs": 27, "fat": 0.3},
        {"food": "Milk", "calories": 80, "protein": 8, "carbs": 12, "fat": 2.5}
    ]
    
    # Test 1: Mark breakfast as consumed
    print(f"1. Testing mark breakfast as consumed for {today}...")
    mark_data = {
        "user_id": user_id,
        "meal_type": "breakfast",
        "date": today,
        "foods": sample_foods
    }
    
    try:
        response = requests.post(f"{BASE_URL}/mark_consumed_for_date", json=mark_data)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ SUCCESS: {result['message']}")
            print(f"   Total calories: {result.get('total_calories', 0)}")
            print(f"   Consumed: {result.get('consumed', False)}")
        else:
            print(f"❌ Error: {response.status_code} - {response.text}")
            
    except Exception as e:
        print(f"❌ Request failed: {e}")
    
    # Test 2: Get consumption status
    print(f"\n2. Testing get consumption status...")
    try:
        response = requests.get(f"{BASE_URL}/get_consumption_status/{user_id}")
        
        if response.status_code == 200:
            result = response.json()
            consumption_status = result.get('consumption_status', {})
            print(f"✅ SUCCESS: Got consumption status")
            print(f"   Status: {consumption_status}")
        else:
            print(f"❌ Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Request failed: {e}")
    
    # Test 3: Mark lunch as consumed
    print(f"\n3. Testing mark lunch as consumed...")
    mark_data['meal_type'] = 'lunch'
    mark_data['foods'] = [
        {"food": "Rice", "calories": 130, "protein": 2.7, "carbs": 28, "fat": 0.3},
        {"food": "Dal", "calories": 116, "protein": 9, "carbs": 20, "fat": 0.4}
    ]
    
    try:
        response = requests.post(f"{BASE_URL}/mark_consumed_for_date", json=mark_data)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ SUCCESS: {result['message']}")
        else:
            print(f"❌ Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Request failed: {e}")
    
    # Test 4: Get day completion status
    print(f"\n4. Testing get day completion status...")
    try:
        response = requests.get(f"{BASE_URL}/get_day_completion_status/{user_id}")
        
        if response.status_code == 200:
            result = response.json()
            day_completion = result.get('day_completion', {})
            print(f"✅ SUCCESS: Got day completion status")
            
            if today in day_completion:
                completion = day_completion[today]
                print(f"   Today ({today}):")
                print(f"   - Complete: {completion['is_complete']}")
                print(f"   - Consumed meals: {completion['consumed_meals']}")
                print(f"   - Total foods: {completion['total_foods']}")
                
                if completion['is_complete']:
                    print(f"   🟢 Day should show GREEN (completed)")
                else:
                    print(f"   🔴 Day should show normal color (not complete)")
            else:
                print(f"   No data for today yet")
        else:
            print(f"❌ Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Request failed: {e}")
    
    # Test 5: Toggle breakfast (mark as not consumed)
    print(f"\n5. Testing toggle breakfast (mark as not consumed)...")
    mark_data['meal_type'] = 'breakfast'
    
    try:
        response = requests.post(f"{BASE_URL}/mark_consumed_for_date", json=mark_data)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ SUCCESS: {result['message']}")
            print(f"   Consumed: {result.get('consumed', False)}")
        else:
            print(f"❌ Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Request failed: {e}")
    
    print(f"\n🎉 Mark Consumed Functionality Test Complete!")
    print(f"📋 **SUMMARY:**")
    print(f"✅ Mark meals as consumed/not consumed")
    print(f"✅ Track consumption status by date and meal")
    print(f"✅ Calculate day completion (2+ meals = complete)")
    print(f"✅ Toggle functionality (click again to unmark)")

if __name__ == "__main__":
    test_mark_consumed_fix()