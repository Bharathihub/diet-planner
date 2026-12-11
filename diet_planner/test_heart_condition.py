#!/usr/bin/env python3

import requests
import json

# Test heart condition food availability
def test_heart_condition():
    base_url = "http://127.0.0.1:5000"
    
    # First, register a user with heart condition
    register_data = {
        "name": "HeartTestUser",
        "age": 45,
        "weight": 75,
        "height": 170,
        "health_conditions": "heart",
        "password": "test123"
    }
    
    print("1. Registering user with heart condition...")
    try:
        response = requests.post(f"{base_url}/register", json=register_data)
        print(f"Registration response: {response.status_code}")
        if response.status_code != 200:
            print(f"Registration failed: {response.text}")
            return
    except Exception as e:
        print(f"Registration error: {e}")
        return
    
    # Login to get user ID
    login_data = {
        "name": "HeartTestUser",
        "password": "test123"
    }
    
    print("2. Logging in...")
    try:
        response = requests.post(f"{base_url}/login", json=login_data)
        if response.status_code == 200:
            user_id = response.json()["user_id"]
            print(f"Login successful! User ID: {user_id}")
        else:
            print(f"Login failed: {response.text}")
            return
    except Exception as e:
        print(f"Login error: {e}")
        return
    
    # Test available foods for heart condition
    print("3. Getting available foods for heart condition...")
    try:
        response = requests.get(f"{base_url}/available_foods/{user_id}")
        if response.status_code == 200:
            data = response.json()
            print(f"Condition detected: {data['condition']}")
            print(f"Total foods available: {data['total_foods']}")
            
            # Show some foods for each meal
            for meal_type, foods in data['foods_by_meal'].items():
                print(f"\n{meal_type.upper()} foods ({len(foods)} available):")
                for i, food in enumerate(foods[:5]):  # Show first 5
                    print(f"  - {food['food']} (safe_for: {food['safe_for']})")
                if len(foods) > 5:
                    print(f"  ... and {len(foods) - 5} more")
        else:
            print(f"Failed to get foods: {response.status_code}")
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Error getting foods: {e}")

if __name__ == "__main__":
    test_heart_condition()