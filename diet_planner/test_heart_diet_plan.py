#!/usr/bin/env python3

import requests

def test_heart_diet_plan():
    base_url = "http://127.0.0.1:5000"
    user_id = 12  # From previous test
    
    print("Testing AI Diet Plan for heart condition...")
    try:
        response = requests.get(f"{base_url}/ai_dietplan/{user_id}")
        if response.status_code == 200:
            data = response.json()
            print(f"Status: {response.status_code}")
            print(f"Condition: {data['condition']}")
            print(f"BMI: {data['bmi']}")
            print(f"Budget: {data['budget']}")
            print(f"Total cost: {data['total_cost']}")
            print(f"Recommended foods: {len(data['recommended_foods'])}")
            
            # Group by meal type
            meals = {}
            for food in data['recommended_foods']:
                meal = food['meal']
                if meal not in meals:
                    meals[meal] = []
                meals[meal].append(food)
            
            for meal_type, foods in meals.items():
                print(f"\n{meal_type.upper()} ({len(foods)} foods):")
                for food in foods[:5]:  # Show first 5
                    print(f"  - {food['food']} (₹{food['price']}, rating: {food['rating']:.1f})")
        else:
            print(f"Failed: {response.status_code}")
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_heart_diet_plan()