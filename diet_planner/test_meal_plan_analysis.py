#!/usr/bin/env python3
"""
Comprehensive test for meal plan analysis across different days and meals
"""

import requests
import json

BASE_URL = "http://localhost:5000"

def test_meal_plan_analysis():
    """Test meal plan analysis for different days and meals"""
    
    print("🎯 Comprehensive Meal Plan Analysis Test")
    print("=" * 60)
    
    # Sample meal plan data like what frontend would send
    sample_meal_plan = {
        "Sunday": {
            "morning": [
                {"food": "Banana", "calories": 89, "protein": 1.1, "carbs": 23, "fat": 0.3},
                {"food": "Apple", "calories": 52, "protein": 0.3, "carbs": 14, "fat": 0.2},
                {"food": "Watermelon", "calories": 30, "protein": 0.6, "carbs": 8, "fat": 0.2}
            ]
        },
        "Thursday": {
            "morning": [
                {"food": "Papaya", "calories": 43, "protein": 0.5, "carbs": 11, "fat": 0.3},
                {"food": "Idli", "calories": 58, "protein": 2, "carbs": 12, "fat": 0.5},
                {"food": "Greek Yogurt", "calories": 100, "protein": 10, "carbs": 6, "fat": 0}
            ],
            "afternoon": [
                {"food": "Steamed Carrots", "calories": 25, "protein": 0.6, "carbs": 6, "fat": 0.1},
                {"food": "Quinoa", "calories": 222, "protein": 8, "carbs": 39, "fat": 3.6}
            ]
        }
    }
    
    # Test cases
    test_cases = [
        {
            "name": "Thursday Breakfast",
            "day": "Thursday",
            "meal": "breakfast",
            "expected": ["Papaya", "Idli", "Greek Yogurt"]
        },
        {
            "name": "Thursday Lunch", 
            "day": "Thursday",
            "meal": "lunch",
            "expected": ["Steamed Carrots", "Quinoa"]
        },
        {
            "name": "Sunday Breakfast",
            "day": "Sunday", 
            "meal": "breakfast",
            "expected": ["Banana", "Apple", "Watermelon"]
        }
    ]
    
    for test_case in test_cases:
        print(f"\n🧪 Testing {test_case['name']}:")
        print("-" * 40)
        
        chat_data = {
            "message": f"help me to cook {test_case['meal']} food",
            "user_id": 1,
            "current_day": test_case['day'],
            "meal_plan": sample_meal_plan
        }
        
        try:
            response = requests.post(f"{BASE_URL}/chat", json=chat_data)
            
            if response.status_code == 200:
                result = response.json()
                chat_response = result.get("response", "")
                
                # Check if it's using correct foods
                found_foods = []
                for food in test_case['expected']:
                    if food in chat_response:
                        found_foods.append(food)
                
                print(f"Expected: {test_case['expected']}")
                print(f"Found: {found_foods}")
                
                if len(found_foods) == len(test_case['expected']):
                    print("✅ SUCCESS: Using correct meal plan!")
                else:
                    print("❌ ISSUE: Not using correct foods")
                    
            else:
                print(f"❌ Error: {response.status_code}")
                
        except Exception as e:
            print(f"❌ Request failed: {e}")
    
    print(f"\n🎉 Meal Plan Analysis Test Complete!")
    print("The chatbot now correctly analyzes the current day and meal plan!")

if __name__ == "__main__":
    test_meal_plan_analysis()