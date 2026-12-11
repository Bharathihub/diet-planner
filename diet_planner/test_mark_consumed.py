#!/usr/bin/env python3
"""
Test the mark_consumed_for_date API endpoint
"""

import requests
import json
from datetime import datetime

def test_mark_consumed_api():
    """Test the mark consumed API endpoint"""
    
    base_url = "http://127.0.0.1:5000"
    
    # Test with existing user (assuming user ID 1 exists)
    user_id = 1
    
    print("=== Testing Mark Consumed API ===")
    
    # Test data
    test_data = {
        "user_id": user_id,
        "meal_type": "breakfast",
        "date": datetime.now().strftime("%Y-%m-%d"),
        "foods": [
            {
                "food": "Oats",
                "calories": 150,
                "protein": 5.0,
                "carbs": 27,
                "fat": 3.0
            },
            {
                "food": "Banana",
                "calories": 105,
                "protein": 1.3,
                "carbs": 27,
                "fat": 0.3
            }
        ]
    }
    
    try:
        # Test marking as consumed
        print(f"1. Testing mark consumed for user {user_id}...")
        response = requests.post(f"{base_url}/mark_consumed_for_date", json=test_data)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Success: {result['message']}")
            print(f"   Date: {result['date']}")
            print(f"   Total calories: {result['total_calories']}")
        else:
            print(f"❌ Error: {response.status_code}")
            print(f"   Response: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Backend not running. Please start the backend first.")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test getting consumption status
    try:
        print(f"\n2. Testing get consumption status...")
        response = requests.get(f"{base_url}/get_consumption_status/{user_id}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Consumption status retrieved")
            print(f"   Week start: {result['week_start']}")
            consumption = result['consumption_status']
            today = datetime.now().strftime("%Y-%m-%d")
            if today in consumption:
                print(f"   Today's status: {consumption[today]}")
            else:
                print(f"   No data for today ({today})")
        else:
            print(f"❌ Error: {response.status_code}")
            print(f"   Response: {response.text}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_mark_consumed_api()