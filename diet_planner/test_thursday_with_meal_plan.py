#!/usr/bin/env python3
"""
Test Thursday with actual meal plan data like frontend sends
"""

import requests
import json

BASE_URL = "http://localhost:5000"

def test_thursday_with_meal_plan():
    """Test Thursday with meal plan data"""
    
    print("🎯 Testing Thursday with Meal Plan Data")
    print("=" * 60)
    
    # Sample meal plan data like what frontend would send
    sample_meal_plan = {
        "Sunday": {
            "morning": [
                {"food": "Banana", "calories": 89, "protein": 1.1, "carbs": 23, "fat": 0.3},
                {"food": "Apple", "calories": 52, "protein": 0.3, "carbs": 14, "fat": 0.2},
                {"food": "Watermelon", "calories": 30, "protein": 0.6, "carbs": 8, "fat": 0.2}
            ],
            "afternoon": [
                {"food": "Mixed Steamed Vegetables", "calories": 35, "protein": 2, "carbs": 7, "fat": 0.3}
            ],
            "dinner": [
                {"food": "Sautéed Spinach", "calories": 23, "protein": 2.9, "carbs": 3.6, "fat": 0.4}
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
                {"food": "Quinoa", "calories": 222, "protein": 8, "carbs": 39, "fat": 3.6},
                {"food": "Whole Wheat Roti", "calories": 71, "protein": 3, "carbs": 15, "fat": 1}
            ],
            "dinner": [
                {"food": "Sautéed Spinach", "calories": 23, "protein": 2.9, "carbs": 3.6, "fat": 0.4},
                {"food": "Baked Sweet Potato", "calories": 112, "protein": 2, "carbs": 26, "fat": 0.1},
                {"food": "Tofu Stir-fry with Rice", "calories": 150, "protein": 18, "carbs": 35, "fat": 8}
            ]
        }
    }
    
    # Test with Thursday breakfast - should get Papaya, Idli, Greek Yogurt
    chat_data = {
        "message": "help me to cook breakfast food",
        "user_id": 1,
        "current_day": "Thursday",
        "meal_plan": sample_meal_plan
    }
    
    try:
        response = requests.post(f"{BASE_URL}/chat", json=chat_data)
        
        if response.status_code == 200:
            result = response.json()
            chat_response = result.get("response", "")
            
            print("📱 **THURSDAY BREAKFAST RESPONSE WITH MEAL PLAN:**")
            print("=" * 50)
            print(chat_response)
            print("=" * 50)
            
            # Check if it's using correct Thursday foods
            expected_foods = ["Papaya", "Idli", "Greek Yogurt"]
            found_foods = []
            
            for food in expected_foods:
                if food in chat_response:
                    found_foods.append(food)
            
            print(f"\n🔍 **ANALYSIS:**")
            print(f"Expected Thursday breakfast foods: {expected_foods}")
            print(f"Found in response: {found_foods}")
            
            if len(found_foods) == len(expected_foods):
                print("✅ SUCCESS: Using correct Thursday meal plan!")
            else:
                print("❌ ISSUE: Still not using correct Thursday foods")
                
        else:
            print(f"❌ Error: {response.status_code}")
            print(response.text)
            
    except Exception as e:
        print(f"❌ Request failed: {e}")

if __name__ == "__main__":
    test_thursday_with_meal_plan()