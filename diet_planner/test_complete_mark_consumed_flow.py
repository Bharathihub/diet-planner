#!/usr/bin/env python3
"""
Test complete mark consumed flow - registration, login, meal plan, and mark consumed
"""

import requests
import json
from datetime import datetime

def test_complete_flow():
    """Test complete flow from registration to marking meals as consumed"""
    
    base_url = "http://127.0.0.1:5000"
    
    print("=== Testing Complete Mark Consumed Flow ===")
    
    # Test 1: Register a new user
    print("\n1. Testing Registration...")
    register_data = {
        "name": "test_mark_user",
        "age": 30,
        "weight": 70.0,
        "height": 170.0,
        "health_conditions": "normal",
        "password": "test123"
    }
    
    try:
        response = requests.post(f"{base_url}/register", json=register_data)
        if response.status_code == 200:
            print("✅ Registration successful")
        else:
            print(f"Registration response: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Registration error: {e}")
    
    # Test 2: Login
    print("\n2. Testing Login...")
    login_data = {
        "name": "test_mark_user",
        "password": "test123"
    }
    
    try:
        response = requests.post(f"{base_url}/login", json=login_data)
        if response.status_code == 200:
            user_data = response.json()
            user_id = user_data["user_id"]
            print(f"✅ Login successful - User ID: {user_id}")
        else:
            print(f"Login failed: {response.status_code} - {response.text}")
            return
    except Exception as e:
        print(f"Login error: {e}")
        return
    
    # Test 3: Get available foods
    print("\n3. Testing Available Foods...")
    try:
        response = requests.get(f"{base_url}/available_foods/{user_id}")
        if response.status_code == 200:
            foods_data = response.json()
            print(f"✅ Available foods loaded - {foods_data['total_foods']} foods")
            
            # Get sample foods for testing
            morning_foods = foods_data['foods_by_meal']['morning'][:2]
            afternoon_foods = foods_data['foods_by_meal']['afternoon'][:2]
            dinner_foods = foods_data['foods_by_meal']['dinner'][:2]
            
        else:
            print(f"❌ Available foods failed: {response.status_code}")
            return
    except Exception as e:
        print(f"Available foods error: {e}")
        return
    
    # Test 4: Mark breakfast as consumed
    print("\n4. Testing Mark Breakfast as Consumed...")
    today = datetime.now().strftime("%Y-%m-%d")
    
    mark_data = {
        "user_id": user_id,
        "meal_type": "breakfast",
        "date": today,
        "foods": morning_foods
    }
    
    try:
        response = requests.post(f"{base_url}/mark_consumed_for_date", json=mark_data)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Breakfast marked: {result['message']}")
            print(f"   Total calories: {result['total_calories']}")
        else:
            print(f"❌ Mark consumed failed: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Mark consumed error: {e}")
    
    # Test 5: Check consumption status
    print("\n5. Testing Consumption Status...")
    try:
        response = requests.get(f"{base_url}/get_consumption_status/{user_id}")
        if response.status_code == 200:
            status_data = response.json()
            today_status = status_data['consumption_status'].get(today, {})
            print(f"✅ Consumption status retrieved")
            print(f"   Today's status: {today_status}")
        else:
            print(f"❌ Consumption status failed: {response.status_code}")
    except Exception as e:
        print(f"Consumption status error: {e}")
    
    # Test 6: Toggle breakfast (mark as not consumed)
    print("\n6. Testing Toggle Breakfast (mark as not consumed)...")
    try:
        response = requests.post(f"{base_url}/mark_consumed_for_date", json=mark_data)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Breakfast toggled: {result['message']}")
        else:
            print(f"❌ Toggle failed: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Toggle error: {e}")
    
    # Test 7: Final status check
    print("\n7. Testing Final Status...")
    try:
        response = requests.get(f"{base_url}/get_consumption_status/{user_id}")
        if response.status_code == 200:
            status_data = response.json()
            today_status = status_data['consumption_status'].get(today, {})
            print(f"✅ Final status: {today_status}")
        else:
            print(f"❌ Final status failed: {response.status_code}")
    except Exception as e:
        print(f"Final status error: {e}")
    
    print("\n=== Complete Flow Test Finished ===")

if __name__ == "__main__":
    test_complete_flow()