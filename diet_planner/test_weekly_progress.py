#!/usr/bin/env python3
"""
Test weekly progress calculation
"""

import requests
import json

def test_weekly_progress():
    """Test weekly progress calculation"""
    
    base_url = "http://127.0.0.1:5000"
    
    # Test with existing user (assuming user ID 1 exists)
    user_id = 1
    
    print("=== Testing Weekly Progress Calculation ===")
    
    try:
        # Get health dashboard
        response = requests.get(f"{base_url}/health_dashboard/{user_id}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Health dashboard loaded")
            
            weekly = data['weekly']
            print(f"\nWeekly Progress:")
            print(f"  Total calories consumed: {weekly['total_calories']}")
            print(f"  Progress percentage: {weekly['progress_percentage']}%")
            print(f"  Meal completion percentage: {weekly['meal_completion_percentage']}%")
            print(f"  Meals consumed: {weekly['meals_consumed']}/{weekly['total_possible_meals']}")
            
            goals = data['goals']
            print(f"\nGoals:")
            print(f"  Weekly calorie goal: {goals['weekly_calories']}")
            print(f"  Daily calorie goal: {goals['daily_calories']}")
            
            # Calculate expected percentage
            expected_percentage = (weekly['total_calories'] / goals['weekly_calories']) * 100
            print(f"\nExpected percentage: {expected_percentage:.1f}%")
            print(f"Actual percentage: {weekly['meal_completion_percentage']}%")
            
            if abs(expected_percentage - weekly['meal_completion_percentage']) < 1:
                print("✅ Percentage calculation is correct!")
            else:
                print("❌ Percentage calculation needs fixing")
                
        else:
            print(f"❌ Error: {response.status_code}")
            print(f"Response: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Backend not running. Please start the backend first.")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_weekly_progress()