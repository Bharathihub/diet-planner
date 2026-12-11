#!/usr/bin/env python3
"""
Test script for the new AI Recipe Assistant chatbot
"""

import requests
import json

BASE_URL = "http://localhost:5000"

def test_new_chatbot():
    """Test the new chatbot with different meal requests"""
    
    print("🧪 Testing New AI Recipe Assistant Chatbot")
    print("=" * 50)
    
    # Test cases that should match the reference image format
    test_cases = [
        {
            "message": "Help me cook breakfast foods",
            "description": "Breakfast cooking request"
        },
        {
            "message": "How to prepare lunch?",
            "description": "Lunch preparation request"
        },
        {
            "message": "Suggest me dinner recipe",
            "description": "Dinner recipe request"
        },
        {
            "message": "Help me cook morning meal",
            "description": "Morning meal request"
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n📝 Test {i}: {test_case['description']}")
        print(f"💬 Message: '{test_case['message']}'")
        
        # Prepare request data
        chat_data = {
            "message": test_case["message"],
            "user_id": 1  # Test user
        }
        
        try:
            # Send chat request
            response = requests.post(f"{BASE_URL}/chat", json=chat_data)
            
            if response.status_code == 200:
                result = response.json()
                chat_response = result.get("response", "")
                current_day = result.get("current_day", "")
                
                print(f"✅ Status: Success")
                print(f"📅 Current Day: {current_day}")
                print(f"🤖 Response:")
                print("-" * 40)
                print(chat_response)
                print("-" * 40)
                
                # Check if response matches expected format
                expected_elements = [
                    "How to Prepare Your",
                    "Today is",
                    "includes:",
                    "Let me guide you",
                    "Tips for bp:",
                    "Enjoy your healthy"
                ]
                
                matches = sum(1 for element in expected_elements if element in chat_response)
                print(f"📊 Format Match: {matches}/{len(expected_elements)} elements found")
                
                if matches >= 4:
                    print("✅ Response format looks good!")
                else:
                    print("⚠️ Response format needs improvement")
                    
            else:
                print(f"❌ Error: {response.status_code}")
                print(f"Response: {response.text}")
                
        except Exception as e:
            print(f"❌ Request failed: {e}")
        
        print("-" * 50)

def test_general_query():
    """Test general chatbot query"""
    print("\n🧪 Testing General Query")
    print("=" * 30)
    
    chat_data = {
        "message": "Hello, what can you do?",
        "user_id": 1
    }
    
    try:
        response = requests.post(f"{BASE_URL}/chat", json=chat_data)
        
        if response.status_code == 200:
            result = response.json()
            chat_response = result.get("response", "")
            print(f"✅ General Response:")
            print(chat_response)
        else:
            print(f"❌ Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Request failed: {e}")

if __name__ == "__main__":
    print("🚀 Starting New Chatbot Tests")
    print("Make sure the Flask app is running on localhost:5000")
    print()
    
    try:
        # Test if server is running
        response = requests.get(f"{BASE_URL}/")
        print("✅ Server is running")
    except:
        print("❌ Server not running. Please start the Flask app first.")
        exit(1)
    
    test_new_chatbot()
    test_general_query()
    
    print("\n🎉 Tests completed!")
    print("\n📋 Expected Output Format:")
    print("- Should show current day (like Friday)")
    print("- Should list foods for the meal")
    print("- Should provide cooking instructions with emojis")
    print("- Should include health tips")
    print("- Should end with encouraging message")