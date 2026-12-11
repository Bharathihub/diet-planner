#!/usr/bin/env python3
"""
Test the specific bell pepper example mentioned by user
"""

import requests
import json

BASE_URL = "http://localhost:5000"

def test_bell_pepper_example():
    """Test the bell pepper dinner example"""
    
    print("🎯 Testing Bell Pepper Dinner Example")
    print("=" * 60)
    
    # Sample meal plan with roasted bell peppers in dinner
    sample_meal_plan = {
        "Thursday": {
            "dinner": [
                {"food": "Roasted Bell Peppers", "calories": 40, "protein": 1, "carbs": 9, "fat": 0.3},
                {"food": "Baked Sweet Potato", "calories": 112, "protein": 2, "carbs": 26, "fat": 0.1},
                {"food": "Sautéed Spinach", "calories": 35, "protein": 2.9, "carbs": 3.6, "fat": 0.4}
            ]
        }
    }
    
    chat_data = {
        "message": "help me to cook dinner food",
        "user_id": 1,
        "current_day": "Thursday",
        "meal_plan": sample_meal_plan
    }
    
    try:
        response = requests.post(f"{BASE_URL}/chat", json=chat_data)
        
        if response.status_code == 200:
            result = response.json()
            chat_response = result.get("response", "")
            
            print("📱 **DINNER RESPONSE WITH BELL PEPPERS:**")
            print("=" * 50)
            print(chat_response)
            print("=" * 50)
            
            # Check for creative suggestions
            if "veggie soup" in chat_response.lower():
                print("✅ SUCCESS: Found veggie soup suggestion!")
            else:
                print("❌ Veggie soup suggestion not found")
            
            if "🍽️ Creative" in chat_response:
                print("✅ SUCCESS: Creative suggestions section present!")
            else:
                print("❌ Creative suggestions section missing")
                
            # Check for bell pepper specific suggestions
            if "bell pepper" in chat_response.lower():
                print("✅ SUCCESS: Bell pepper mentioned in suggestions!")
            else:
                print("❌ Bell pepper not mentioned in suggestions")
                
        else:
            print(f"❌ Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Request failed: {e}")

if __name__ == "__main__":
    test_bell_pepper_example()