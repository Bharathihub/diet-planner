#!/usr/bin/env python3
"""
Debug script to check if new higher-calorie foods are being returned by the API
"""

import requests
import json

def test_new_foods():
    # Create test user
    user_data = {
        'name': 'debug_new_foods',
        'age': 30,
        'weight': 70,
        'height': 170,
        'health_conditions': 'diabetes',
        'diet_preference': 'veg',
        'password': 'test123',
        'email': 'debug_new_foods@example.com',
        'phone': '1234567890'
    }
    
    try:
        # Register and login
        requests.post('http://127.0.0.1:5000/register', json=user_data)
        login_response = requests.post('http://127.0.0.1:5000/login', 
                                     json={'name': user_data['name'], 'password': 'test123'})
        
        if login_response.status_code != 200:
            print("Login failed")
            return
        
        user_id = login_response.json()['user_id']
        
        # Get foods
        foods_response = requests.get(f'http://127.0.0.1:5000/available_foods/{user_id}')
        if foods_response.status_code != 200:
            print("Foods request failed")
            return
        
        foods_data = foods_response.json()
        
        print("=== CHECKING FOR NEW HIGH-CALORIE FOODS ===")
        
        # Check for specific new foods
        new_foods_to_check = [
            "Diabetes Oatmeal Bowl",
            "Protein Smoothie", 
            "Avocado Toast",
            "Quinoa Vegetable Bowl",
            "Lentil Rice Bowl",
            "Grilled Salmon with Vegetables"
        ]
        
        found_foods = []
        all_food_names = []
        
        for meal_type, foods in foods_data.items():
            if meal_type != 'message':
                for food in foods:
                    all_food_names.append(food['name'])
                    if food['name'] in new_foods_to_check:
                        found_foods.append(f"{food['name']} ({food['calories']} cal)")
        
        print(f"Total foods available: {len(all_food_names)}")
        print(f"New high-calorie foods found: {len(found_foods)}")
        
        if found_foods:
            print("✅ Found new foods:")
            for food in found_foods:
                print(f"  - {food}")
        else:
            print("❌ No new high-calorie foods found!")
            print("\nFirst 10 available foods:")
            for food_name in all_food_names[:10]:
                print(f"  - {food_name}")
        
        # Check highest calorie foods by meal
        print("\n=== HIGHEST CALORIE FOODS BY MEAL ===")
        for meal_type, foods in foods_data.items():
            if meal_type != 'message':
                sorted_foods = sorted(foods, key=lambda x: x['calories'], reverse=True)
                print(f"\n{meal_type.upper()} (top 5):")
                for food in sorted_foods[:5]:
                    print(f"  - {food['name']}: {food['calories']} cal")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_new_foods()