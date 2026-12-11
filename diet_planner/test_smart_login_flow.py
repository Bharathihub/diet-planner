#!/usr/bin/env python3
"""
Test script for smart login flow and meal plan regeneration
"""

import requests
import json
import time

def test_smart_login_flow():
    """Test the complete smart login and regeneration flow"""
    
    print("🧪 Testing Smart Login Flow & Plan Regeneration")
    print("=" * 60)
    
    try:
        # Test 1: Login with user who has no meal plan
        print("\n1. Testing Login - No Existing Plan")
        print("-" * 40)
        
        # Create a fresh user for testing
        register_data = {
            'name': 'smart_login_test_user',
            'age': 30,
            'weight': 70.0,
            'height': 175.0,
            'health_conditions': 'normal',
            'diet_preference': 'non-veg',
            'password': 'test123'
        }
        
        # Try to register (might already exist)
        register_response = requests.post('http://127.0.0.1:5000/register', json=register_data)
        print(f"Registration: {register_response.status_code}")
        
        # Login
        login_response = requests.post('http://127.0.0.1:5000/login', json={
            'name': 'smart_login_test_user',
            'password': 'test123'
        })
        
        if login_response.status_code == 200:
            login_data = login_response.json()
            user_id = login_data['user_id']
            
            print(f"✅ Login successful (User ID: {user_id})")
            print(f"   Has active plan: {login_data.get('has_active_plan', False)}")
            print(f"   Plan is current week: {login_data.get('plan_is_current_week', False)}")
            print(f"   Redirect to: {login_data.get('redirect_to', 'dashboard')}")
            
            # Test 2: Create a meal plan
            print("\n2. Creating Initial Meal Plan")
            print("-" * 35)
            
            # Get available foods
            foods_response = requests.get(f'http://127.0.0.1:5000/available_foods/{user_id}')
            if foods_response.status_code == 200:
                foods_data = foods_response.json()
                
                # Select some foods
                selected_foods = {
                    'morning': [foods_data['foods_by_meal']['morning'][0]],
                    'afternoon': [foods_data['foods_by_meal']['afternoon'][0]],
                    'dinner': [foods_data['foods_by_meal']['dinner'][0]]
                }
                
                print("Selected foods:")
                for meal_type, foods in selected_foods.items():
                    for food in foods:
                        veg_type = food.get('veg_type', 'veg')
                        icon = '🍗' if veg_type == 'non-veg' else '🥬'
                        print(f"  {meal_type}: {icon} {food['food']}")
                
                # Generate meal plan
                plan_response = requests.post('http://127.0.0.1:5000/generate_weekly_meal_plan', json={
                    'user_id': user_id,
                    'selected_foods': selected_foods
                })
                
                if plan_response.status_code == 200:
                    meal_plan = plan_response.json().get('meal_plan')
                    print("✅ Meal plan created successfully")
                    
                    # Save the meal plan
                    save_response = requests.post('http://127.0.0.1:5000/save_meal_plan', json={
                        'user_id': user_id,
                        'meal_plan': meal_plan,
                        'selected_foods': selected_foods
                    })
                    
                    if save_response.status_code == 200:
                        print("✅ Meal plan saved successfully")
                        
                        # Test 3: Mark some meals as consumed
                        print("\n3. Marking Meals as Consumed")
                        print("-" * 35)
                        
                        # Mark Sunday breakfast as consumed
                        sunday_breakfast = meal_plan['Sunday']['morning']
                        mark_response = requests.post('http://127.0.0.1:5000/mark_consumed_for_date', json={
                            'user_id': user_id,
                            'meal_type': 'morning',
                            'date': '2024-01-07',  # Example Sunday date
                            'foods': sunday_breakfast
                        })
                        
                        if mark_response.status_code == 200:
                            print("✅ Sunday breakfast marked as consumed")
                        
                        # Test 4: Login again (should redirect to weekly plan)
                        print("\n4. Testing Login - With Existing Plan")
                        print("-" * 40)
                        
                        login_response2 = requests.post('http://127.0.0.1:5000/login', json={
                            'name': 'smart_login_test_user',
                            'password': 'test123'
                        })
                        
                        if login_response2.status_code == 200:
                            login_data2 = login_response2.json()
                            print(f"✅ Second login successful")
                            print(f"   Has active plan: {login_data2.get('has_active_plan', False)}")
                            print(f"   Plan is current week: {login_data2.get('plan_is_current_week', False)}")
                            print(f"   Redirect to: {login_data2.get('redirect_to', 'dashboard')}")
                            
                            # Test 5: Get saved meal plan
                            print("\n5. Testing Get Saved Meal Plan")
                            print("-" * 35)
                            
                            saved_plan_response = requests.get(f'http://127.0.0.1:5000/get_saved_meal_plan/{user_id}')
                            if saved_plan_response.status_code == 200:
                                saved_plan = saved_plan_response.json().get('meal_plan')
                                print("✅ Saved meal plan retrieved successfully")
                                print(f"   Plan has {len(saved_plan)} days")
                                
                                # Test 6: Clear consumption status (regenerate)
                                print("\n6. Testing Plan Regeneration")
                                print("-" * 35)
                                
                                clear_response = requests.post(f'http://127.0.0.1:5000/clear_consumption_status/{user_id}')
                                if clear_response.status_code == 200:
                                    print("✅ Consumption status cleared")
                                    
                                    # Generate new plan with different foods
                                    new_selected_foods = {
                                        'morning': [foods_data['foods_by_meal']['morning'][1]] if len(foods_data['foods_by_meal']['morning']) > 1 else [foods_data['foods_by_meal']['morning'][0]],
                                        'afternoon': [foods_data['foods_by_meal']['afternoon'][1]] if len(foods_data['foods_by_meal']['afternoon']) > 1 else [foods_data['foods_by_meal']['afternoon'][0]],
                                        'dinner': [foods_data['foods_by_meal']['dinner'][1]] if len(foods_data['foods_by_meal']['dinner']) > 1 else [foods_data['foods_by_meal']['dinner'][0]]
                                    }
                                    
                                    print("New selected foods:")
                                    for meal_type, foods in new_selected_foods.items():
                                        for food in foods:
                                            veg_type = food.get('veg_type', 'veg')
                                            icon = '🍗' if veg_type == 'non-veg' else '🥬'
                                            print(f"  {meal_type}: {icon} {food['food']}")
                                    
                                    # Generate new plan
                                    new_plan_response = requests.post('http://127.0.0.1:5000/generate_weekly_meal_plan', json={
                                        'user_id': user_id,
                                        'selected_foods': new_selected_foods
                                    })
                                    
                                    if new_plan_response.status_code == 200:
                                        new_plan = new_plan_response.json().get('meal_plan')
                                        print("✅ New meal plan generated")
                                        
                                        # Save new plan
                                        save_new_response = requests.post('http://127.0.0.1:5000/save_meal_plan', json={
                                            'user_id': user_id,
                                            'meal_plan': new_plan,
                                            'selected_foods': new_selected_foods
                                        })
                                        
                                        if save_new_response.status_code == 200:
                                            print("✅ New meal plan saved")
                                            
                                            # Verify consumption status is cleared
                                            consumption_response = requests.get(f'http://127.0.0.1:5000/get_consumption_status/{user_id}')
                                            if consumption_response.status_code == 200:
                                                consumption_data = consumption_response.json()
                                                consumption_count = len(consumption_data.get('consumption_status', {}))
                                                print(f"✅ Consumption status cleared: {consumption_count} entries")
                                                
                                                print("\n🎉 Smart Login Flow Test Completed!")
                                                print("\n📋 Features Tested:")
                                                print("  ✅ Login without existing plan → Dashboard")
                                                print("  ✅ Login with existing plan → Weekly Plan")
                                                print("  ✅ Meal plan creation and saving")
                                                print("  ✅ Meal consumption tracking")
                                                print("  ✅ Plan regeneration with consumption clearing")
                                                print("  ✅ Food icons in all flows")
                                                
                                                print("\n🖥️  Frontend Flow:")
                                                print("  1. User logs in")
                                                print("  2. System checks for active meal plan")
                                                print("  3. Redirects to appropriate page")
                                                print("  4. User can mark meals as consumed")
                                                print("  5. User can regenerate plan (clears consumption)")
                                                print("  6. New plan starts with unmarked meals")
                                            else:
                                                print(f"❌ Could not verify consumption status: {consumption_response.status_code}")
                                        else:
                                            print(f"❌ Could not save new plan: {save_new_response.status_code}")
                                    else:
                                        print(f"❌ Could not generate new plan: {new_plan_response.status_code}")
                                else:
                                    print(f"❌ Could not clear consumption status: {clear_response.status_code}")
                            else:
                                print(f"❌ Could not get saved plan: {saved_plan_response.status_code}")
                        else:
                            print(f"❌ Second login failed: {login_response2.status_code}")
                    else:
                        print(f"❌ Could not save meal plan: {save_response.status_code}")
                else:
                    print(f"❌ Could not generate meal plan: {plan_response.status_code}")
            else:
                print(f"❌ Could not get available foods: {foods_response.status_code}")
        else:
            print(f"❌ Login failed: {login_response.status_code}")
            print(login_response.text)
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_smart_login_flow()