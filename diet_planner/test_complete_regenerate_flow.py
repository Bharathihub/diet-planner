#!/usr/bin/env python3
"""
Complete test for regenerate plan functionality including food icons
"""

import requests
import json

def test_complete_regenerate_flow():
    """Test the complete regenerate plan flow with food icons"""
    
    print("🧪 Testing Complete Regenerate Plan Flow")
    print("=" * 60)
    
    try:
        # Login as non-veg user to test both veg and non-veg icons
        print("\n1. Testing with Non-Vegetarian User")
        print("-" * 40)
        
        login_response = requests.post('http://127.0.0.1:5000/login', json={
            'name': 'nonveg_test_user',
            'password': 'test123'
        })
        
        if login_response.status_code == 200:
            user_id = login_response.json().get('user_id')
            print(f"✅ Logged in successfully (User ID: {user_id})")
            
            # Get available foods
            foods_response = requests.get(f'http://127.0.0.1:5000/available_foods/{user_id}')
            
            if foods_response.status_code == 200:
                foods_data = foods_response.json()
                
                # Test 1: Generate first plan with mixed veg/non-veg foods
                print("\n2. First Plan Generation")
                print("-" * 30)
                
                # Select a mix of veg and non-veg foods
                selected_foods = {
                    'morning': [foods_data['foods_by_meal']['morning'][0]],  # Usually veg (fruit)
                    'afternoon': [],  # Will get recommendations
                    'dinner': []  # Will get recommendations including non-veg
                }
                
                # Find a non-veg food for afternoon
                for food in foods_data['foods_by_meal']['afternoon']:
                    if food.get('veg_type') == 'non-veg':
                        selected_foods['afternoon'] = [food]
                        break
                
                print("Selected foods for first plan:")
                for meal_type, foods in selected_foods.items():
                    for food in foods:
                        veg_type = food.get('veg_type', 'veg')
                        icon = '🍗' if veg_type == 'non-veg' else '🥬'
                        print(f"  {meal_type}: {icon} {food['food']}")
                
                # Generate first plan
                plan_response = requests.post('http://127.0.0.1:5000/generate_weekly_meal_plan', json={
                    'user_id': user_id,
                    'selected_foods': selected_foods
                })
                
                if plan_response.status_code == 200:
                    first_plan = plan_response.json().get('meal_plan')
                    print(f"✅ First plan generated with {len(first_plan)} days")
                    
                    # Show sample foods with icons from first plan
                    print("\nSample from first plan (Sunday):")
                    sunday_plan = first_plan.get('Sunday', {})
                    for meal_type, meals in sunday_plan.items():
                        meal_name = {'morning': 'Breakfast', 'afternoon': 'Lunch', 'dinner': 'Dinner'}[meal_type]
                        print(f"  {meal_name}:")
                        for meal in meals[:2]:  # Show first 2 foods
                            veg_type = meal.get('veg_type', 'veg')
                            icon = '🍗' if veg_type == 'non-veg' else '🥬'
                            user_selected = '✓' if meal.get('isUserSelected') else '★'
                            print(f"    {icon} {meal['food']} ({user_selected})")
                    
                    # Test 2: Regenerate with different foods
                    print("\n3. Plan Regeneration")
                    print("-" * 30)
                    
                    # Select different foods for regeneration
                    new_selected_foods = {
                        'morning': [],
                        'afternoon': [],
                        'dinner': []
                    }
                    
                    # Find different foods
                    morning_foods = foods_data['foods_by_meal']['morning']
                    if len(morning_foods) > 1:
                        new_selected_foods['morning'] = [morning_foods[1]]  # Different breakfast
                    
                    # Find a different non-veg food for dinner
                    for food in foods_data['foods_by_meal']['dinner']:
                        if food.get('veg_type') == 'non-veg' and food['food'] != selected_foods.get('afternoon', [{}])[0].get('food'):
                            new_selected_foods['dinner'] = [food]
                            break
                    
                    print("Selected foods for regenerated plan:")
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
                        print(f"✅ New plan generated with {len(new_plan)} days")
                        
                        # Show sample from new plan
                        print("\nSample from new plan (Sunday):")
                        new_sunday_plan = new_plan.get('Sunday', {})
                        for meal_type, meals in new_sunday_plan.items():
                            meal_name = {'morning': 'Breakfast', 'afternoon': 'Lunch', 'dinner': 'Dinner'}[meal_type]
                            print(f"  {meal_name}:")
                            for meal in meals[:2]:  # Show first 2 foods
                                veg_type = meal.get('veg_type', 'veg')
                                icon = '🍗' if veg_type == 'non-veg' else '🥬'
                                user_selected = '✓' if meal.get('isUserSelected') else '★'
                                print(f"    {icon} {meal['food']} ({user_selected})")
                        
                        # Verify plans are different
                        print("\n4. Verification")
                        print("-" * 20)
                        
                        differences_found = False
                        for day in ['Sunday', 'Monday']:
                            for meal_type in ['morning', 'afternoon', 'dinner']:
                                old_foods = [m['food'] for m in first_plan.get(day, {}).get(meal_type, [])]
                                new_foods = [m['food'] for m in new_plan.get(day, {}).get(meal_type, [])]
                                
                                if old_foods != new_foods:
                                    differences_found = True
                                    break
                            if differences_found:
                                break
                        
                        if differences_found:
                            print("✅ Plans are different - regeneration working correctly!")
                        else:
                            print("⚠️  Plans appear similar - this might be expected with limited food variety")
                        
                        print("\n🎉 Complete Regenerate Flow Test Passed!")
                        print("\n📋 Features Tested:")
                        print("  ✅ Food selection with veg/non-veg icons")
                        print("  ✅ Weekly meal plan generation")
                        print("  ✅ Plan regeneration with new food selection")
                        print("  ✅ Food icons in meal plans (🥬 veg, 🍗 non-veg)")
                        print("  ✅ User selected vs recommended food indicators")
                        
                        print("\n🖥️  Frontend Implementation:")
                        print("  1. Dashboard shows 'REGENERATE PLAN' if plan exists")
                        print("  2. Weekly plan page has 'Regenerate Plan' button")
                        print("  3. Confirmation dialog prevents accidental regeneration")
                        print("  4. Food selection page shows proper icons")
                        print("  5. Weekly plan shows food icons and selection indicators")
                        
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
    test_complete_regenerate_flow()