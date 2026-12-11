#!/usr/bin/env python3

import requests
import json

def test_condition(condition_name, user_suffix):
    base_url = "http://127.0.0.1:5000"
    
    # Register user with specific condition
    register_data = {
        "name": f"Test{user_suffix}User",
        "age": 35,
        "weight": 70,
        "height": 165,
        "health_conditions": condition_name,
        "password": "test123"
    }
    
    print(f"\n=== Testing {condition_name.upper()} condition ===")
    
    try:
        # Register
        response = requests.post(f"{base_url}/register", json=register_data)
        if response.status_code != 200:
            print(f"Registration failed: {response.text}")
            return
        
        # Login
        login_data = {"name": f"Test{user_suffix}User", "password": "test123"}
        response = requests.post(f"{base_url}/login", json=login_data)
        if response.status_code != 200:
            print(f"Login failed: {response.text}")
            return
        
        user_id = response.json()["user_id"]
        
        # Test available foods
        response = requests.get(f"{base_url}/available_foods/{user_id}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Condition: {data['condition']}")
            print(f"✅ Total foods: {data['total_foods']}")
            
            # Count foods per meal
            for meal_type, foods in data['foods_by_meal'].items():
                print(f"   {meal_type}: {len(foods)} foods")
        else:
            print(f"❌ Failed to get foods: {response.text}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

def test_all_conditions():
    conditions = [
        ("normal", "Normal"),
        ("diabetes", "Diabetes"), 
        ("hypertension", "Hypertension"),
        ("heart", "Heart"),
        ("obesity", "Obesity"),
        ("bp", "BP")
    ]
    
    print("Testing all health conditions from dropdown...")
    
    for condition, suffix in conditions:
        test_condition(condition, suffix)
    
    print("\n=== Summary ===")
    print("All conditions should show available foods.")
    print("If any condition shows 0 foods, there's an issue with the dataset or mapping.")

if __name__ == "__main__":
    test_all_conditions()