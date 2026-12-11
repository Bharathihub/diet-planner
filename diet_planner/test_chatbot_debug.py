#!/usr/bin/env python3
"""
Debug the chatbot to see why it's not giving proper responses
"""

import requests
import json

BASE_URL = "http://127.0.0.1:5000"
user_id = 50

def test_chatbot():
    print("🤖 Testing Chatbot Debug")
    print("=" * 50)
    
    # Test the chat API
    chat_data = {
        "user_id": user_id,
        "message": "Help me cook breakfast"
    }
    
    print(f"Sending message: {chat_data['message']}")
    
    try:
        response = requests.post(f"{BASE_URL}/chat", json=chat_data)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Response received:")
            print(f"User condition: {result.get('user_condition')}")
            print(f"Response: {result.get('response')}")
        else:
            print(f"❌ Error: {response.status_code} - {response.text}")
    
    except Exception as e:
        print(f"❌ Exception: {e}")
    
    # Also check if user has meal plan
    print("\n" + "=" * 50)
    print("📅 Checking user's meal plan...")
    
    try:
        response = requests.get(f"{BASE_URL}/get_current_meal_plan/{user_id}")
        
        if response.status_code == 200:
            data = response.json()
            if data.get('has_plan'):
                meal_plan = data.get('meal_plan', {})
                print(f"✅ User has meal plan")
                print(f"Week: {data.get('week_start')} to {data.get('week_end')}")
                print(f"Available dates: {list(meal_plan.keys())}")
                
                # Check today's plan
                from datetime import datetime
                today = datetime.now().strftime("%Y-%m-%d")
                print(f"Today's date: {today}")
                
                if today in meal_plan:
                    today_plan = meal_plan[today]
                    print(f"Today's meals: {list(today_plan.keys())}")
                    if 'breakfast' in today_plan:
                        breakfast_foods = [f['food'] for f in today_plan['breakfast']]
                        print(f"Breakfast foods: {breakfast_foods}")
                    else:
                        print("❌ No breakfast in today's plan")
                else:
                    print(f"❌ No plan for today ({today})")
            else:
                print("❌ User has no meal plan")
        else:
            print(f"❌ Error getting meal plan: {response.status_code}")
    
    except Exception as e:
        print(f"❌ Exception checking meal plan: {e}")

if __name__ == "__main__":
    test_chatbot()