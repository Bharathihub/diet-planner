#!/usr/bin/env python3
"""
Debug script to check the actual API response structure
"""

import requests
import json

def debug_api_response():
    # Create test user
    user_data = {
        'name': 'debug_api_response',
        'age': 30,
        'weight': 70,
        'height': 170,
        'health_conditions': 'diabetes',
        'diet_preference': 'veg',
        'password': 'test123',
        'email': 'debug_api_response@example.com',
        'phone': '1234567890'
    }
    
    try:
        # Register and login
        print("Registering user...")
        reg_response = requests.post('http://127.0.0.1:5000/register', json=user_data)
        print(f"Registration status: {reg_response.status_code}")
        
        print("Logging in...")
        login_response = requests.post('http://127.0.0.1:5000/login', 
                                     json={'name': user_data['name'], 'password': 'test123'})
        print(f"Login status: {login_response.status_code}")
        
        if login_response.status_code != 200:
            print(f"Login failed: {login_response.text}")
            return
        
        user_id = login_response.json()['user_id']
        print(f"User ID: {user_id}")
        
        # Get foods
        print("Getting available foods...")
        foods_response = requests.get(f'http://127.0.0.1:5000/available_foods/{user_id}')
        print(f"Foods response status: {foods_response.status_code}")
        
        if foods_response.status_code != 200:
            print(f"Foods request failed: {foods_response.text}")
            return
        
        foods_data = foods_response.json()
        print(f"Foods response type: {type(foods_data)}")
        print(f"Foods response keys: {foods_data.keys() if isinstance(foods_data, dict) else 'Not a dict'}")
        
        # Print the actual response structure
        print("\n=== RAW API RESPONSE ===")
        print(json.dumps(foods_data, indent=2)[:1000] + "..." if len(str(foods_data)) > 1000 else json.dumps(foods_data, indent=2))
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_api_response()