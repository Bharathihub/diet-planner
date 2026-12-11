#!/usr/bin/env python3
"""
Test BP condition after fixing the dataset
"""

import requests
import json

def test_bp_condition():
    """Test BP condition with the API"""
    
    base_url = "http://127.0.0.1:5000"
    
    # Test user ID (BP user)
    user_id = 53
    
    print("=== Testing BP Condition Fix ===")
    
    try:
        # Test available foods endpoint
        response = requests.get(f"{base_url}/available_foods/{user_id}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ API Success!")
            print(f"User condition: {data.get('condition', 'unknown')}")
            print(f"Total foods available: {data.get('total_foods', 0)}")
            
            foods_by_meal = data.get('foods_by_meal', {})
            for meal_type, foods in foods_by_meal.items():
                print(f"{meal_type.title()}: {len(foods)} foods")
                if foods:
                    print(f"  Sample foods: {[f['food'] for f in foods[:3]]}")
        else:
            print(f"❌ API Error: {response.status_code}")
            print(f"Response: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Backend not running. Please start the backend first.")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_bp_condition()