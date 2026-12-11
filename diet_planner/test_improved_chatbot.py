#!/usr/bin/env python3

import requests
import json

def test_chatbot_with_food_detection():
    """Test the improved chatbot with food detection"""
    
    # Test with user 50 who has an active meal plan
    user_id = 50
    
    # Test cases
    test_cases = [
        {
            "message": "How to prepare breakfast with apple, orange, banana?",
            "description": "Test food detection - should find day with these foods"
        },
        {
            "message": "How to cook my Monday breakfast?",
            "description": "Test day-specific request"
        },
        {
            "message": "Help me prepare breakfast",
            "description": "Test general breakfast request (should use today - Monday)"
        },
        {
            "message": "How to make Sunday breakfast?",
            "description": "Test specific day request"
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n=== TEST {i}: {test_case['description']} ===")
        print(f"Message: {test_case['message']}")
        
        try:
            response = requests.post('http://localhost:5000/chat', json={
                'message': test_case['message'],
                'user_id': user_id,
                'context': {}
            })
            
            if response.status_code == 200:
                data = response.json()
                print(f"Response: {data['response'][:200]}...")
                print(f"User condition: {data.get('user_condition', 'Unknown')}")
            else:
                print(f"Error: {response.status_code} - {response.text}")
                
        except Exception as e:
            print(f"Request failed: {e}")

if __name__ == "__main__":
    test_chatbot_with_food_detection()