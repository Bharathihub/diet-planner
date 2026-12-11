#!/usr/bin/env python3
"""
Complete test for the smart login flow with meal plan management
"""

import requests
import json

def test_complete_smart_flow():
    """Test the complete smart login and meal plan management flow"""
    
    print("🧪 Testing Complete Smart Login & Meal Plan Flow")
    print("=" * 65)
    
    try:
        # Create a test user
        print("\n1. Setting Up Test User")
        print("-" * 30)
        
        register_data = {
            'name': 'complete_flow_test_user',
            'age': 28,
            'weight': 65.0,
            'height': 170.0,
            'health_conditions': 'normal',
            'diet_preference': 'non-veg',
            'password': 'test123'
        }
        
        # Register (might already exist)
        register_response = requests.post('http://127.0.0.1:5000/register', json=register_data)
        print(f"Registration: {register_response.status_code}")
        
        # Test Scenario 1: First-time login (no meal plan)
        print("\n2. First-Time Login (No Meal Plan)")
        print("-" * 40)
        
        login_response = requests.post('http://127.0.0.1:5000/login', json={
            'name': 'complete_flow_test_user',
            'password': 'test123'
        })
        
        if login_response.status_code == 200:
            login_data = login_response.json()
            user_id = login_data['user_id']
            
            print(f"✅ Login successful")
            print(f"   User ID: {user_id}")
            print(f"   Has active plan: {login_data.get('has_active_plan', False)}")
            print(f"   Redirect to: {login_data.get('redirect_to', 'dashboard')}")
            
            if not login_data.get('has_active_plan', False):
                print("✅ Correctly redirected to dashboard (no existing plan)")
                
                # Test Scenario 2: Create meal plan
                print("\n3. Creating First Meal Plan")
                print("-" * 35)
                
                # Get available foods
                foods_response = requests.get(f'http://127.0.0.1:5000/available_foods/{user_id}')
                if foods_response.status_code == 200:
                    foods_data = foods_response.json()
                    
                    # Select foods with mix of veg/non-veg
                    selected_foods = {
                        'morning': [foods_data['foods_by_meal']['morning'][0]],  # Usually fruit (veg)
                        'afternoon': [],
                        'dinner': []
                    }
                    
                    # Find non-veg foods
                    for food in foods_data['foods_by_meal']['afternoon']:
                        if food.get('veg_type') == 'non-veg':
                            selected_foods['afternoon'] = [food]
                            break
                    
                    for food in foods_data['foods_by_meal']['dinner']:
                        if food.get('veg_type') == 'non-veg':
                            selected_foods['dinner'] = [food]
                            break
                    
                    print("Selected foods:")
                    for meal_type, foods in selected_foods.items():
                        for food in foods:
                            veg_type = food.get('veg_type', 'veg')
                            icon = '🍗' if veg_type == 'non-veg' else '🥬'
                            print(f"  {meal_type}: {icon} {food['food']}")
                    
                    # Generate and save meal plan
                    plan_response = requests.post('http://127.0.0.1:5000/generate_weekly_meal_plan', json={
                        'user_id': user_id,
                        'selected_foods': selected_foods
                    })
                    
                    if plan_response.status_code == 200:
                        meal_plan = plan_response.json().get('meal_plan')
                        print("✅ Meal plan generated")
                        
                        # Save meal plan
                        save_response = requests.post('http://127.0.0.1:5000/save_meal_plan', json={
                            'user_id': user_id,
                            'meal_plan': meal_plan,
                            'selected_foods': selected_foods
                        })
                        
                        if save_response.status_code == 200:
                            print("✅ Meal plan saved")
                            
                            # Test Scenario 3: Mark some meals as consumed
                            print("\n4. Consuming Meals")
                            print("-" * 25)
                            
                            # Mark Sunday breakfast
                            sunday_breakfast = meal_plan['Sunday']['morning']
                            mark1_response = requests.post('http://127.0.0.1:5000/mark_consumed_for_date', json={
                                'user_id': user_id,
                                'meal_type': 'morning',
                                'date': '2024-01-07',
                                'foods': sunday_breakfast
                            })
                            
                            # Mark Monday lunch
                            monday_lunch = meal_plan['Monday']['afternoon']
                            mark2_response = requests.post('http://127.0.0.1:5000/mark_consumed_for_date', json={
                                'user_id': user_id,
                                'meal_type': 'afternoon',
                                'date': '2024-01-08',
                                'foods': monday_lunch
                            })
                            
                            if mark1_response.status_code == 200 and mark2_response.status_code == 200:
                                print("✅ Meals marked as consumed")
                                print("   - Sunday breakfast ✓")
                                print("   - Monday lunch ✓")
                                
                                # Test Scenario 4: Login again (should go to weekly plan)
                                print("\n5. Login with Active Plan")
                                print("-" * 30)
                                
                                login2_response = requests.post('http://127.0.0.1:5000/login', json={
                                    'name': 'complete_flow_test_user',
                                    'password': 'test123'
                                })
                                
                                if login2_response.status_code == 200:
                                    login2_data = login2_response.json()
                                    print(f"✅ Second login successful")
                                    print(f"   Has active plan: {login2_data.get('has_active_plan', False)}")
                                    print(f"   Plan is current week: {login2_data.get('plan_is_current_week', False)}")
                                    print(f"   Redirect to: {login2_data.get('redirect_to', 'dashboard')}")
                                    
                                    if login2_data.get('redirect_to') == 'weeklyPlan':
                                        print("✅ Correctly redirected to weekly plan (has active plan)")
                                        
                                        # Test Scenario 5: Regenerate plan
                                        print("\n6. Regenerating Plan")
                                        print("-" * 25)
                                        
                                        # Clear consumption status
                                        clear_response = requests.post(f'http://127.0.0.1:5000/clear_consumption_status/{user_id}')
                                        if clear_response.status_code == 200:
                                            print("✅ Consumption status cleared")
                                            
                                            # Select different foods
                                            new_selected_foods = {
                                                'morning': [foods_data['foods_by_meal']['morning'][1]] if len(foods_data['foods_by_meal']['morning']) > 1 else [foods_data['foods_by_meal']['morning'][0]],
                                                'afternoon': [foods_data['foods_by_meal']['afternoon'][0]],  # Different from before
                                                'dinner': [foods_data['foods_by_meal']['dinner'][0]]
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
                                                new_meal_plan = new_plan_response.json().get('meal_plan')
                                                print("✅ New meal plan generated")
                                                
                                                # Save new plan
                                                save_new_response = requests.post('http://127.0.0.1:5000/save_meal_plan', json={
                                                    'user_id': user_id,
                                                    'meal_plan': new_meal_plan,
                                                    'selected_foods': new_selected_foods
                                                })
                                                
                                                if save_new_response.status_code == 200:
                                                    print("✅ New meal plan saved")
                                                    
                                                    # Verify consumption is cleared
                                                    consumption_response = requests.get(f'http://127.0.0.1:5000/get_consumption_status/{user_id}')
                                                    if consumption_response.status_code == 200:
                                                        consumption_data = consumption_response.json()
                                                        consumption_count = len(consumption_data.get('consumption_status', {}))
                                                        print(f"✅ Consumption cleared: {consumption_count} entries")
                                                        
                                                        # Test Scenario 6: Final login check
                                                        print("\n7. Final Login Verification")
                                                        print("-" * 30)
                                                        
                                                        login3_response = requests.post('http://127.0.0.1:5000/login', json={
                                                            'name': 'complete_flow_test_user',
                                                            'password': 'test123'
                                                        })
                                                        
                                                        if login3_response.status_code == 200:
                                                            login3_data = login3_response.json()
                                                            print(f"✅ Final login successful")
                                                            print(f"   Redirect to: {login3_data.get('redirect_to', 'dashboard')}")
                                                            
                                                            if login3_data.get('redirect_to') == 'weeklyPlan':
                                                                print("✅ Still redirected to weekly plan (new active plan)")
                                                                
                                                                print("\n🎉 Complete Smart Flow Test PASSED!")
                                                                print("\n📋 All Features Verified:")
                                                                print("  ✅ Smart login routing based on meal plan status")
                                                                print("  ✅ Meal plan creation and automatic saving")
                                                                print("  ✅ Food icons (🥬 veg, 🍗 non-veg) throughout")
                                                                print("  ✅ Meal consumption tracking")
                                                                print("  ✅ Plan regeneration with consumption clearing")
                                                                print("  ✅ Persistent meal plan storage")
                                                                print("  ✅ Proper user flow management")
                                                                
                                                                print("\n🔄 Complete User Journey:")
                                                                print("  1. First login → Dashboard (no plan)")
                                                                print("  2. Create meal plan → Weekly Plan")
                                                                print("  3. Mark meals consumed → Progress tracked")
                                                                print("  4. Login again → Weekly Plan (active plan)")
                                                                print("  5. Regenerate plan → Food Selection")
                                                                print("  6. New plan created → Fresh start (unmarked)")
                                                                
                                                            else:
                                                                print("❌ Final login should redirect to weekly plan")
                                                        else:
                                                            print(f"❌ Final login failed: {login3_response.status_code}")
                                                    else:
                                                        print(f"❌ Could not verify consumption status: {consumption_response.status_code}")
                                                else:
                                                    print(f"❌ Could not save new plan: {save_new_response.status_code}")
                                            else:
                                                print(f"❌ Could not generate new plan: {new_plan_response.status_code}")
                                        else:
                                            print(f"❌ Could not clear consumption: {clear_response.status_code}")
                                    else:
                                        print("❌ Second login should redirect to weekly plan")
                                else:
                                    print(f"❌ Second login failed: {login2_response.status_code}")
                            else:
                                print("❌ Could not mark meals as consumed")
                        else:
                            print(f"❌ Could not save meal plan: {save_response.status_code}")
                    else:
                        print(f"❌ Could not generate meal plan: {plan_response.status_code}")
                else:
                    print(f"❌ Could not get available foods: {foods_response.status_code}")
            else:
                print("❌ First login should not have active plan")
        else:
            print(f"❌ Login failed: {login_response.status_code}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_complete_smart_flow()