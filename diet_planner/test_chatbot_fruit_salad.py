#!/usr/bin/env python3
"""
Test chatbot fruit salad response
"""

import requests
import json

def test_chatbot():
    """Test chatbot with fruit salad request"""
    
    base_url = "http://127.0.0.1:5000"
    
    # Test with user ID 1
    user_id = 1
    
    print("=== Testing Chatbot Fruit Salad Response ===\n")
    
    test_messages = [
        "suggest me fruit salad for breakfast",
        "how to make a smoothie?",
        "give me nutrition tips",
        "what should I eat for dinner?"
    ]
    
    for message in test_messages:
        print(f"User: {message}")
        print("-" * 50)
        
        try:
            response = requests.post(f"{base_url}/chat", json={
                "message": message,
                "user_id": user_id,
                "context": {}
            })
            
            if response.status_code == 200:
                data = response.json()
                print(f"Bot: {data['response']}\n")
            else:
                print(f"Error: {response.status_code} - {response.text}\n")
                
        except Exception as e:
            print(f"Error: {e}\n")

if __name__ == "__main__":
    test_chatbot()