#!/usr/bin/env python3
"""
Test Thursday meal plan analysis with debugging
"""

import requests
import json

BASE_URL = "http://localhost:5000"

def test_thursday_debug():
    """Test Thursday meal plan analysis"""
    
    print("🎯 Testing Thursday Meal Plan Analysis")
    print("=" * 60)
    
    # Test with Thursday breakfast - should get Papaya, Idli, Greek Yogurt
    chat_data = {
        "message": "help me to cook breakfast food",
        "user_id": 1,
        "current_day": "Thursday"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/chat", json=chat_data)
        
        if response.status_code == 200:
            result = response.json()
            chat_response = result.get("response", "")
            
            print("📱 **THURSDAY BREAKFAST RESPONSE:**")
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
                print("❌ ISSUE: Not using correct Thursday foods")
                print("🔧 Need to fix meal plan data retrieval")
                
        else:
            print(f"❌ Error: {response.status_code}")
            print(response.text)
            
    except Exception as e:
        print(f"❌ Request failed: {e}")

if __name__ == "__main__":
    test_thursday_debug()