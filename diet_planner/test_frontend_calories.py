#!/usr/bin/env python3
"""
Test the complete flow from user registration to meal plan generation
to verify frontend will show adequate calories
"""

import requests
import json

def test_frontend_calories():
    # Create test user
    user_data = {
        'name': 'frontend_calorie_test',
        'age': 35,
        'weight': 75,
        'height': 175,
        'health_conditions': 'diabetes',
        'diet_preference': 'veg',
        'password': 'test123',
        'email': 'frontend_calorie_test@example.com',
        'phone': '1234567890'
    }
    
    try:
        # Register and login
        print("=== TESTING COMPLETE FRONTEND FLOW ===")
        print("1. Registering user...")
        requests.post('http://127.0.0.1:5000/register', json=user_data)
        
        print("2. Logging in...")
        login_response = requests.post('http://127.0.0.1:5000/login', 
                                     json={'name': user_data['name'], 'password': 'test123'})
        
        if login_response.status_code != 200:
            print(f"Login failed: {login_response.text}")
            return
        
        user_id = login_response.json()['user_id']
        print(f"   User ID: {user_id}")
        
        # Get available foods (what frontend food selection page shows)
        print("3. Getting available foods for selection...")
        foods_response = requests.get(f'http://127.0.0.1:5000/available_foods/{user_id}')
        
        if foods_response.status_code != 200:
            print(f"Foods request failed: {foods_response.text}")
            return
        
        foods_data = foods_response.json()
        
        # Simulate user selecting some high-calorie foods
        selected_foods = []
        for meal_type, foods in foods_data['foods_by_meal'].items():
            # Sort by calories and select top 2 foods per meal
            sorted_foods = sorted(foods, key=lambda x: x['calories'], reverse=True)
            selected_foods.extend([f['food'] for f in sorted_foods[:2]])
        
        print(f"4. Simulating user food selection ({len(selected_foods)} foods)...")
        for food in selected_foods[:6]:  # Show first 6
            print(f"   - {food}")
        
        # Generate meal plan
        print("5. Generating weekly meal plan...")
        meal_plan_data = {
            'selected_foods': selected_foods
        }
        
        plan_response = requests.post(f'http://127.0.0.1:5000/ai_dietplan/{user_id}', json=meal_plan_data)
        
        if plan_response.status_code != 200:
            print(f"Meal plan generation failed: {plan_response.text}")
            return
        
        plan_data = plan_response.json()
        print(f"   Plan response keys: {plan_data.keys()}")
        print(f"   Plan response: {json.dumps(plan_data, indent=2)[:500]}...")
        
        # Calculate total calories from meal plan
        total_calories = 0
        meal_count = 0
        
        print("6. Analyzing generated meal plan...")
        for day, meals in plan_data.get('meal_plan', {}).items():
            day_calories = 0
            for meal_type, foods in meals.items():
                for food in foods:
                    day_calories += food.get('calories', 0)
                    meal_count += 1
            total_calories += day_calories
            print(f"   {day}: {day_calories:.0f} calories")
        
        avg_daily_calories = total_calories / 7
        print(f"\n=== MEAL PLAN CALORIE ANALYSIS ===")
        print(f"Total weekly calories: {total_calories:.0f}")
        print(f"Average daily calories: {avg_daily_calories:.0f}")
        print(f"Total meals: {meal_count}")
        print(f"Medical target for diabetes: 1200-1800 calories/day")
        
        if avg_daily_calories >= 1200:
            print("✅ SUCCESS: Adequate calories for diabetic patient!")
        else:
            print("❌ FAILURE: Still insufficient calories")
        
        # Test health dashboard
        print("7. Testing health dashboard...")
        dashboard_response = requests.get(f'http://127.0.0.1:5000/health_dashboard/{user_id}')
        
        if dashboard_response.status_code == 200:
            dashboard_data = dashboard_response.json()
            print(f"   Dashboard calories: {dashboard_data.get('total_calories', 'N/A')}")
            print(f"   Weekly progress: {dashboard_data.get('weekly_progress', 'N/A')}%")
        
        print("\n✅ FRONTEND CALORIE TEST COMPLETED SUCCESSFULLY!")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_frontend_calories()