#!/usr/bin/env python3

import requests

def test_fresh_bp():
    base_url = "http://127.0.0.1:5000"
    
    print("=== TESTING FRESH BP USER ===\n")
    
    # Register completely new user with 'bp' condition
    register_data = {
        "name": "FreshBPUser2024",
        "age": 50,
        "weight": 80,
        "height": 175,
        "health_conditions": "bp",
        "password": "fresh123"
    }
    
    try:
        # Register
        print("1. Registering fresh BP user...")
        response = requests.post(f"{base_url}/register", json=register_data)
        if response.status_code != 200:
            print(f"❌ Registration failed: {response.text}")
            return
        
        print("✅ Registration successful")
        
        # Login
        print("2. Logging in...")
        login_data = {"name": "FreshBPUser2024", "password": "fresh123"}
        response = requests.post(f"{base_url}/login", json=login_data)
        if response.status_code != 200:
            print(f"❌ Login failed: {response.text}")
            return
        
        user_id = response.json()["user_id"]
        print(f"✅ Login successful, User ID: {user_id}")
        
        # Test available foods
        print("3. Getting available foods...")
        response = requests.get(f"{base_url}/available_foods/{user_id}")
        print(f"Response status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Foods loaded successfully!")
            print(f"   Input condition: bp")
            print(f"   Detected condition: {data['condition']}")
            print(f"   Total foods: {data['total_foods']}")
            
            # Show sample foods for each meal
            for meal_type, foods in data['foods_by_meal'].items():
                sample_foods = [food['food'] for food in foods[:3]]
                print(f"   {meal_type}: {len(foods)} foods - {', '.join(sample_foods)}")
                
        else:
            print(f"❌ Failed to get foods: {response.status_code}")
            print(f"   Error response: {response.text}")
            
            # Let's also check what the backend thinks about this user
            print(f"\n4. Debugging - checking user data in database...")
            # We can't directly query the DB, but let's see if we can get any info
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_fresh_bp()