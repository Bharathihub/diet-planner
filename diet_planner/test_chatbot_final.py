#!/usr/bin/env python3

import requests
import json

def test_final_chatbot():
    """Final test of the improved chatbot"""
    
    user_id = 50
    
    test_cases = [
        "How to prepare breakfast with apple and banana?",
        "I want to cook breakfast with orange and apple",
        "Help me make breakfast with idli",
        "How to prepare lunch?",
        "What's for dinner today?",
        "How to cook Tuesday lunch?",
    ]
    
    for i, message in enumerate(test_cases, 1):
        print(f"\n=== TEST {i} ===")
        print(f"Q: {message}")
        
        try:
            response = requests.post('http://localhost:5000/chat', json={
                'message': message,
                'user_id': user_id,
                'context': {}
            })
            
            if response.status_code == 200:
                data = response.json()
                # Extract the day and foods from response
                response_text = data['response']
                if "breakfast includes:" in response_text:
                    foods_part = response_text.split("breakfast includes:")[1].split("\n")[0].strip()
                    day_part = response_text.split("Your ")[1].split(" ")[0]
                    print(f"A: {day_part} → {foods_part}")
                elif "lunch includes:" in response_text:
                    foods_part = response_text.split("lunch includes:")[1].split("\n")[0].strip()
                    day_part = response_text.split("Your ")[1].split(" ")[0]
                    print(f"A: {day_part} → {foods_part}")
                elif "dinner includes:" in response_text:
                    foods_part = response_text.split("dinner includes:")[1].split("\n")[0].strip()
                    day_part = response_text.split("Your ")[1].split(" ")[0]
                    print(f"A: {day_part} → {foods_part}")
                else:
                    print(f"A: {response_text[:100]}...")
                    
            else:
                print(f"Error: {response.status_code}")
                
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    test_final_chatbot()