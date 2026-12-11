#!/usr/bin/env python3
"""
Test complete BP user flow - registration, login, and food selection
"""

import requests
import json

def test_complete_bp_flow():
    """Test complete BP user flow"""
    
    base_url = "http://127.0.0.1:5000"
    
    print("=== Testing Complete BP User Flow ===")
    
    # Test 1: Register a new BP user
    print("\n1. Testing Registration...")
    register_data = {
        "name": "test_bp_user",
        "age": 40,
        "weight": 80.0,
        "height": 175.0,
        "health_conditions": "bp",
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
        "name": "test_bp_user",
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
    
    # Test 3: Get available foods for BP condition
    print("\n3. Testing Available Foods for BP...")
    try:
        response = requests.get(f"{base_url}/available_foods/{user_id}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Available foods loaded successfully!")
            print(f"   User condition: {data['condition']}")
            print(f"   Total foods: {data['total_foods']}")
            
            foods_by_meal = data['foods_by_meal']
            for meal_type, foods in foods_by_meal.items():
                print(f"   {meal_type.title()}: {len(foods)} foods")
                if foods:
                    sample_foods = [f['food'] for f in foods[:3]]
                    print(f"     Sample: {', '.join(sample_foods)}")
        else:
            print(f"❌ Available foods failed: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Available foods error: {e}")
    
    # Test 4: Generate AI diet plan
    print("\n4. Testing AI Diet Plan...")
    try:
        response = requests.get(f"{base_url}/ai_dietplan/{user_id}?budget=300")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ AI Diet plan generated successfully!")
            print(f"   Condition: {data['condition']}")
            print(f"   Total cost: ₹{data['total_cost']}")
            print(f"   Recommended foods: {len(data['recommended_foods'])}")
        else:
            print(f"❌ AI Diet plan failed: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"AI Diet plan error: {e}")
    
    print("\n=== BP Flow Test Complete ===")

if __name__ == "__main__":
    test_complete_bp_flow()