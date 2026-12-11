#!/usr/bin/env python3
"""
Debug script to check why daily calories are still low for diabetic users
"""

import requests
import json

def debug_daily_calories():
    print("=== DEBUGGING DAILY CALORIE CALCULATION ===")
    
    # Create diabetic test user
    user_data = {
        'name': 'debug_daily_calories',
        'age': 30,
        'weight': 70,
        'height': 170,
        'health_conditions': 'diabetes',
        'diet_preference': 'veg',
        'password': 'test123',
        'email': 'debug_daily_calories@example.com',
        'phone': '1234567890'
    }
    
    try:
        # Register and login
        print("1. Registering and logging in...")
        requests.post('http://127.0.0.1:5000/register', json=user_data)
        login_response = requests.post('http://127.0.0.1:5000/login', 
                                     json={'name': user_data['name'], 'password': 'test123'})
        
        if login_response.status_code != 200:
            print(f"❌ Login failed: {login_response.text}")
            return
        
        user_id = login_response.json()['user_id']
        print(f"   User ID: {user_id}")
        
        # Get available foods
        print("2. Getting available foods...")
        foods_response = requests.get(f'http://127.0.0.1:5000/available_foods/{user_id}')
        
        if foods_response.status_code != 200:
            print(f"❌ Foods request failed: {foods_response.text}")
            return
        
        foods_data = foods_response.json()
        
        print("3. Analyzing food selection for meal plan generation...")
        
        # Simulate what the frontend does - select foods and generate meal plan
        selected_foods = []
        
        for meal_type, foods in foods_data['foods_by_meal'].items():
            print(f"\n{meal_type.upper()} foods available: {len(foods)}")
            
            # Sort by calories (highest first) like frontend does
            sorted_foods = sorted(foods, key=lambda x: x['calories'], reverse=True)
            
            # Show top 5 foods
            print("Top 5 highest calorie foods:")
            for i, food in enumerate(sorted_foods[:5]):
                print(f"  {i+1}. {food['food']}: {food['calories']} cal")
            
            # Select top 3 foods (what user might select)
            selected_foods.extend([f['food'] for f in sorted_foods[:3]])
        
        print(f"\n4. Selected foods for meal plan: {len(selected_foods)} foods")
        for food in selected_foods:
            print(f"   - {food}")
        
        # Generate meal plan using the AI endpoint
        print("5. Generating meal plan...")
        meal_plan_data = {
            'selected_foods': selected_foods
        }
        
        plan_response = requests.post(f'http://127.0.0.1:5000/ai_dietplan/{user_id}', json=meal_plan_data)
        
        if plan_response.status_code != 200:
            print(f"❌ Meal plan generation failed: {plan_response.text}")
            return
        
        plan_data = plan_response.json()
        
        # Check what the meal plan contains
        print("6. Analyzing generated meal plan...")
        print(f"   Response keys: {list(plan_data.keys())}")
        
        if 'recommended_foods' in plan_data:
            recommended_foods = plan_data['recommended_foods']
            print(f"   Recommended foods: {len(recommended_foods)}")
            
            # Calculate total calories from recommended foods
            total_calories = 0
            meal_breakdown = {}
            
            for food in recommended_foods:
                meal = food.get('meal', 'unknown')
                calories = food.get('calories', 0)  # This might be missing!
                
                if meal not in meal_breakdown:
                    meal_breakdown[meal] = {'foods': [], 'calories': 0}
                
                meal_breakdown[meal]['foods'].append(food['food'])
                meal_breakdown[meal]['calories'] += calories
                total_calories += calories
                
                print(f"   - {food['food']} ({meal}): {calories} cal")
            
            print(f"\n7. Daily calorie breakdown:")
            for meal, data in meal_breakdown.items():
                print(f"   {meal}: {data['calories']} cal ({len(data['foods'])} foods)")
            
            print(f"\n   TOTAL DAILY CALORIES: {total_calories} cal")
            print(f"   TARGET FOR DIABETES: 1500-1800 cal")
            
            if total_calories < 1500:
                print(f"   ❌ INSUFFICIENT: {1500 - total_calories} calories below minimum!")
                print("   🔍 ISSUE: The AI meal plan generator is not providing enough calories")
            else:
                print(f"   ✅ ADEQUATE: Meets diabetes requirements")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_daily_calories()