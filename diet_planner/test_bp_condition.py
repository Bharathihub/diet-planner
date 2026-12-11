#!/usr/bin/env python3

import requests

def test_bp_condition():
    base_url = "http://127.0.0.1:5000"
    
    print("=== TESTING BP CONDITION MAPPING ===\n")
    
    # Register user with 'bp' condition
    register_data = {
        "name": "TestBPUser",
        "age": 45,
        "weight": 75,
        "height": 170,
        "health_conditions": "bp",  # This should map to hypertension
        "password": "test123"
    }
    
    try:
        # Register
        response = requests.post(f"{base_url}/register", json=register_data)
        if response.status_code != 200:
            print(f"❌ Registration failed: {response.text}")
            return
        
        print("✅ Registration successful")
        
        # Login
        login_data = {"name": "TestBPUser", "password": "test123"}
        response = requests.post(f"{base_url}/login", json=login_data)
        if response.status_code != 200:
            print(f"❌ Login failed: {response.text}")
            return
        
        user_id = response.json()["user_id"]
        print(f"✅ Login successful, User ID: {user_id}")
        
        # Test available foods
        response = requests.get(f"{base_url}/available_foods/{user_id}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Foods loaded successfully!")
            print(f"   Input condition: bp")
            print(f"   Mapped condition: {data['condition']}")
            print(f"   Total foods: {data['total_foods']}")
            
            # Show sample foods
            for meal_type, foods in data['foods_by_meal'].items():
                sample_foods = [food['food'] for food in foods[:3]]
                print(f"   {meal_type}: {len(foods)} foods - {', '.join(sample_foods)}")
                
        else:
            print(f"❌ Failed to get foods: {response.status_code}")
            print(f"   Error: {response.text}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_bp_condition()