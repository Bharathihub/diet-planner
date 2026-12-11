#!/usr/bin/env python3
"""
Test the enhanced chatbot with creative meal suggestions
"""

import requests
import json

BASE_URL = "http://localhost:5000"

def test_creative_suggestions():
    """Test creative meal suggestions for different meals"""
    
    print("🎯 Testing Creative Meal Suggestions")
    print("=" * 60)
    
    # Sample meal plan with various foods
    sample_meal_plan = {
        "Thursday": {
            "morning": [
                {"food": "Papaya", "calories": 43, "protein": 0.5, "carbs": 11, "fat": 0.3},
                {"food": "Oats", "calories": 150, "protein": 5, "carbs": 27, "fat": 3},
                {"food": "Greek Yogurt", "calories": 100, "protein": 10, "carbs": 6, "fat": 0}
            ],
            "afternoon": [
                {"food": "Steamed Carrots", "calories": 25, "protein": 0.6, "carbs": 6, "fat": 0.1},
                {"food": "Quinoa", "calories": 222, "protein": 8, "carbs": 39, "fat": 3.6},
                {"food": "Steamed Broccoli", "calories": 55, "protein": 4, "carbs": 11, "fat": 0.6}
            ],
            "dinner": [
                {"food": "Roasted Bell Peppers", "calories": 40, "protein": 1, "carbs": 9, "fat": 0.3},
                {"food": "Baked Sweet Potato", "calories": 112, "protein": 2, "carbs": 26, "fat": 0.1},
                {"food": "Tofu Stir-fry with Rice", "calories": 150, "protein": 18, "carbs": 35, "fat": 8}
            ]
        }
    }
    
    # Test different meals
    test_cases = [
        {"meal": "breakfast", "day": "Thursday"},
        {"meal": "lunch", "day": "Thursday"}, 
        {"meal": "dinner", "day": "Thursday"}
    ]
    
    for test_case in test_cases:
        print(f"\n🍽️ Testing {test_case['meal'].title()} Creative Suggestions:")
        print("-" * 50)
        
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
                
                # Extract creative suggestions section
                if "🍽️ Creative" in chat_response:
                    creative_section = chat_response.split("🍽️ Creative")[1].split("✨")[0]
                    print("🎨 Creative Suggestions Found:")
                    print(creative_section.strip())
                else:
                    print("❌ No creative suggestions found")
                    
            else:
                print(f"❌ Error: {response.status_code}")
                
        except Exception as e:
            print(f"❌ Request failed: {e}")
    
    print(f"\n🎉 Creative Meal Suggestions Test Complete!")

if __name__ == "__main__":
    test_creative_suggestions()