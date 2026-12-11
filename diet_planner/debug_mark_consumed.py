#!/usr/bin/env python3
"""
Debug script to test mark consumed functionality with real user data
"""

import requests
import json
from datetime import datetime

BASE_URL = "http://127.0.0.1:5000"

def debug_mark_consumed():
    print("🔍 Debugging Mark as Consumed Issue")
    print("=" * 50)
    
    # Test with user ID 50 (from the logs)
    user_id = 50
    test_date = datetime.now().strftime("%Y-%m-%d")
    
    print(f"Testing with User ID: {user_id}")
    print(f"Test Date: {test_date}")
    
    # First, check if user exists and has a meal plan
    print("\n1. Checking user's current meal plan...")
    try:
        response = requests.get(f"{BASE_URL}/get_current_meal_plan/{user_id}")
        if response.status_code == 200:
            meal_plan_data = response.json()
            if meal_plan_data.get('has_plan'):
                print("   ✅ User has active meal plan")
                
                # Get today's meal plan
                meal_plan = meal_plan_data.get('meal_plan', {})
                today_meals = meal_plan.get(test_date, {})
                
                if today_meals:
                    print(f"   Today's meals available: {list(today_meals.keys())}")
                    
                    # Test with breakfast foods
                    breakfast_foods = today_meals.get('breakfast', [])
                    if breakfast_foods:
                        print(f"   Breakfast foods: {[f['food'] for f in breakfast_foods]}")
                        
                        # Test marking breakfast
                        print("\n2. Testing mark breakfast as consumed...")
                        mark_data = {
                            "user_id": user_id,
                            "meal_type": "breakfast",
                            "date": test_date,
                            "foods": breakfast_foods
                        }
                        
                        response = requests.post(f"{BASE_URL}/mark_consumed_for_date", json=mark_data)
                        
                        if response.status_code == 200:
                            result = response.json()
                            print(f"   ✅ Success: {result.get('message')}")
                            
                            # Check consumption status
                            print("\n3. Checking consumption status...")
                            status_response = requests.get(f"{BASE_URL}/get_consumption_status/{user_id}")
                            if status_response.status_code == 200:
                                status = status_response.json()
                                today_status = status.get('consumption_status', {}).get(test_date, {})
                                print(f"   Today's status: {today_status}")
                            else:
                                print(f"   ❌ Failed to get status: {status_response.status_code}")
                        else:
                            print(f"   ❌ Failed to mark: {response.status_code} - {response.text}")
                    else:
                        print("   ❌ No breakfast foods found in meal plan")
                else:
                    print(f"   ❌ No meals found for today ({test_date})")
            else:
                print("   ❌ User has no active meal plan")
        else:
            print(f"   ❌ Failed to get meal plan: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # Test with sample data anyway
    print("\n4. Testing with sample data...")
    sample_foods = [
        {
            "food": "Banana",
            "calories": 105,
            "protein": 1.3,
            "carbs": 27,
            "fat": 0.4
        }
    ]
    
    mark_data = {
        "user_id": user_id,
        "meal_type": "lunch",
        "date": test_date,
        "foods": sample_foods
    }
    
    try:
        response = requests.post(f"{BASE_URL}/mark_consumed_for_date", json=mark_data)
        if response.status_code == 200:
            result = response.json()
            print(f"   ✅ Sample test success: {result.get('message')}")
        else:
            print(f"   ❌ Sample test failed: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"   ❌ Sample test error: {e}")

if __name__ == "__main__":
    debug_mark_consumed()