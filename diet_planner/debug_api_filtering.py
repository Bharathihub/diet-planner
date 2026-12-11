#!/usr/bin/env python3

import requests
import pandas as pd

def debug_api_filtering():
    """Debug the actual API filtering to see what's happening"""
    
    # First check the dataset directly
    print("=== CHECKING DATASET DIRECTLY ===")
    df = pd.read_csv('training_dataset.csv')
    
    # Check foods for each condition
    conditions = ['diabetes', 'heart', 'obesity', 'hypertension']
    
    for condition in conditions:
        condition_foods = df[df['safe_for'].str.contains(condition, na=False)]['food'].unique()
        print(f"{condition.upper()}: {len(condition_foods)} foods")
        print(f"  Sample: {list(condition_foods[:5])}")
    
    print("\n=== TESTING API ENDPOINTS ===")
    
    # Test API endpoints
    base_url = "http://127.0.0.1:5000"
    
    # Create test users for each condition
    test_users = {}
    
    for condition in conditions:
        username = f"Debug{condition.title()}"
        
        # Register
        register_data = {
            "name": username,
            "age": 35,
            "weight": 70,
            "height": 170,
            "health_conditions": condition,
            "password": "debug123"
        }
        
        try:
            response = requests.post(f"{base_url}/register", json=register_data)
            if response.status_code == 200:
                # Login
                login_data = {"name": username, "password": "debug123"}
                login_response = requests.post(f"{base_url}/login", json=login_data)
                if login_response.status_code == 200:
                    user_id = login_response.json()["user_id"]
                    test_users[condition] = user_id
                    print(f"✅ Created user for {condition}: ID {user_id}")
                else:
                    print(f"❌ Login failed for {condition}")
            else:
                print(f"❌ Registration failed for {condition}: {response.text}")
        except Exception as e:
            print(f"❌ Error creating {condition} user: {e}")
    
    print("\n=== COMPARING API RESPONSES ===")
    
    # Test each user's available foods
    for condition, user_id in test_users.items():
        try:
            response = requests.get(f"{base_url}/available_foods/{user_id}")
            if response.status_code == 200:
                data = response.json()
                print(f"\n{condition.upper()} (User ID: {user_id}):")
                print(f"  Detected condition: {data['condition']}")
                print(f"  Total foods: {data['total_foods']}")
                
                # Show breakfast foods specifically
                morning_foods = data['foods_by_meal'].get('morning', [])
                print(f"  Morning foods ({len(morning_foods)}): {[f['food'] for f in morning_foods[:5]]}")
                
                # Check if problematic foods are present
                all_foods = []
                for meal_foods in data['foods_by_meal'].values():
                    all_foods.extend([f['food'] for f in meal_foods])
                
                problematic = []
                if condition == 'diabetes':
                    problematic = [f for f in all_foods if any(bad in f.lower() for bad in ['mango', 'banana', 'dosa'])]
                elif condition == 'obesity':
                    problematic = [f for f in all_foods if any(bad in f.lower() for bad in ['mango', 'paneer'])]
                
                if problematic:
                    print(f"  ⚠️  Problematic foods found: {problematic}")
                else:
                    print(f"  ✅ No problematic foods found")
                    
            else:
                print(f"❌ API failed for {condition}: {response.text}")
        except Exception as e:
            print(f"❌ Error testing {condition}: {e}")

if __name__ == "__main__":
    debug_api_filtering()