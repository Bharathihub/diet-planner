#!/usr/bin/env python3
"""
Test script to verify the regenerate plan functionality
"""

import requests
import json

def test_regenerate_plan_flow():
    """Test the complete regenerate plan flow"""
    
    print("🧪 Testing Regenerate Plan Functionality")
    print("=" * 50)
    
    try:
        # 1. Login as a test user
        print("\n1. Logging in as test user...")
        login_response = requests.post('http://127.0.0.1:5000/login', json={
            'name': 'nonveg_test_user',
            'password': 'test123'
        })
        
        if login_response.status_code == 200:
            user_id = login_response.json().get('user_id')
            print(f"✅ Logged in successfully (User ID: {user_id})")
            
            # 2. Get available foods (simulating food selection page)
            print("\n2. Getting available foods for selection...")
            foods_response = requests.get(f'http://127.0.0.1:5000/available_foods/{user_id}')
            
            if foods_response.status_code == 200:
                foods_data = foods_response.json()
                print("✅ Available foods loaded successfully")
                
                # 3. Simulate food selection
                print("\n3. Simulating food selection...")
                selected_foods = {
                    'morning': [foods_data['foods_by_meal']['morning'][0]],  # Select first breakfast food
                    'afternoon': [foods_data['foods_by_meal']['afternoon'][0]],  # Select first lunch food
                    'dinner': [foods_data['foods_by_meal']['dinner'][0]]  # Select first dinner food
                }
                
                for meal_type, foods in selected_foods.items():
                    for food in foods:
                        veg_type = food.get('veg_type', 'veg')
                        icon = '🍗' if veg_type == 'non-veg' else '🥬'
                        print(f"  {meal_type}: {icon} {food['food']}")
                
                # 4. Generate first meal plan
                print("\n4. Generating first weekly meal plan...")
                plan_response = requests.post('http://127.0.0.1:5000/generate_weekly_meal_plan', json={
                    'user_id': user_id,
                    'selected_foods': selected_foods
                })
                
                if plan_response.status_code == 200:
                    first_plan = plan_response.json().get('meal_plan')
                    print("✅ First meal plan generated successfully")
                    print(f"   Plan includes {len(first_plan)} days")
                    
                    # Show sample from first plan
                    sunday_breakfast = first_plan.get('Sunday', {}).get('morning', [])
                    if sunday_breakfast:
                        print(f"   Sunday breakfast: {sunday_breakfast[0]['food']}")
                    
                    # 5. Simulate regeneration - select different foods
                    print("\n5. Simulating plan regeneration with different foods...")
                    new_selected_foods = {
                        'morning': [foods_data['foods_by_meal']['morning'][1]],  # Select second breakfast food
                        'afternoon': [foods_data['foods_by_meal']['afternoon'][1]],  # Select second lunch food
                        'dinner': [foods_data['foods_by_meal']['dinner'][1]]  # Select second dinner food
                    }
                    
                    print("   New food selections:")
                    for meal_type, foods in new_selected_foods.items():
                        for food in foods:
                            veg_type = food.get('veg_type', 'veg')
                            icon = '🍗' if veg_type == 'non-veg' else '🥬'
                            print(f"     {meal_type}: {icon} {food['food']}")
                    
                    # 6. Generate new meal plan
                    print("\n6. Generating new weekly meal plan...")
                    new_plan_response = requests.post('http://127.0.0.1:5000/generate_weekly_meal_plan', json={
                        'user_id': user_id,
                        'selected_foods': new_selected_foods
                    })
                    
                    if new_plan_response.status_code == 200:
                        new_plan = new_plan_response.json().get('meal_plan')
                        print("✅ New meal plan generated successfully")
                        
                        # Compare plans
                        new_sunday_breakfast = new_plan.get('Sunday', {}).get('morning', [])
                        if new_sunday_breakfast and sunday_breakfast:
                            old_food = sunday_breakfast[0]['food']
                            new_food = new_sunday_breakfast[0]['food']
                            
                            print(f"\n📊 Plan Comparison:")
                            print(f"   Old Sunday breakfast: {old_food}")
                            print(f"   New Sunday breakfast: {new_food}")
                            
                            if old_food != new_food:
                                print("✅ Plans are different - regeneration working correctly!")
                            else:
                                print("⚠️  Plans are the same - this might be expected if same foods were selected")
                        
                        print("\n🎉 Regenerate Plan Flow Test Completed!")
                        print("\nFrontend Flow:")
                        print("1. User clicks 'Regenerate Plan' button")
                        print("2. Current meal plan is cleared")
                        print("3. Selected foods are reset")
                        print("4. User is taken to food selection page")
                        print("5. User selects new foods")
                        print("6. New weekly meal plan is generated")
                        
                    else:
                        print(f"❌ New plan generation failed: {new_plan_response.status_code}")
                else:
                    print(f"❌ First plan generation failed: {plan_response.status_code}")
            else:
                print(f"❌ Foods loading failed: {foods_response.status_code}")
        else:
            print(f"❌ Login failed: {login_response.status_code}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_regenerate_plan_flow()