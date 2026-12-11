#!/usr/bin/env python3
"""
Test the new dataset with the API
"""

import requests
import json

BASE_URL = "http://127.0.0.1:5000"
user_id = 50

def test_new_dataset():
    print("🧪 Testing New Dataset")
    print("=" * 50)
    
    # Test AI diet plan generation
    print("1. Testing AI diet plan generation...")
    
    response = requests.post(f"{BASE_URL}/ai_dietplan/{user_id}", 
                           json={"budget": 300},
                           headers={'Content-Type': 'application/json'})
    
    if response.status_code == 200:
        result = response.json()
        print(f"✅ Diet plan generated successfully!")
        print(f"User condition: {result.get('condition')}")
        print(f"Total foods recommended: {len(result.get('recommended_foods', []))}")
        
        # Show foods by meal type
        foods = result.get('recommended_foods', [])
        meals = {}
        for food in foods:
            meal = food['meal']
            if meal not in meals:
                meals[meal] = []
            meals[meal].append(food['food'])
        
        for meal, food_list in meals.items():
            print(f"\n{meal.upper()} foods: {food_list}")
    
    else:
        print(f"❌ Error: {response.status_code} - {response.text}")
    
    # Test available foods API
    print("\n" + "=" * 50)
    print("2. Testing available foods API...")
    
    response = requests.get(f"{BASE_URL}/available_foods/{user_id}")
    
    if response.status_code == 200:
        result = response.json()
        print(f"✅ Available foods loaded successfully!")
        print(f"User condition: {result.get('condition')}")
        print(f"Total unique foods: {result.get('total_foods')}")
        
        foods_by_meal = result.get('foods_by_meal', {})
        for meal, foods in foods_by_meal.items():
            print(f"\n{meal.upper()}: {len(foods)} foods available")
            food_names = [f['food'] for f in foods[:5]]  # Show first 5
            print(f"Sample: {food_names}")
    
    else:
        print(f"❌ Error: {response.status_code} - {response.text}")

if __name__ == "__main__":
    test_new_dataset()