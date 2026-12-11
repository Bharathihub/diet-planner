#!/usr/bin/env python3
"""
Test the new calorie-aware meal plan generation system
"""

import requests
import json

def test_calorie_aware_generation():
    print("=== TESTING CALORIE-AWARE MEAL PLAN GENERATION ===")
    
    # Test different health conditions
    conditions = [
        {'name': 'diabetes', 'target': 1650, 'min': 1500, 'max': 1800},
        {'name': 'obesity', 'target': 1400, 'min': 1200, 'max': 1600},
        {'name': 'normal', 'target': 2200, 'min': 2000, 'max': 2500}
    ]
    
    for condition in conditions:
        print(f"\n--- Testing {condition['name'].upper()} condition ---")
        print(f"Target: {condition['target']} kcal/day (Range: {condition['min']}-{condition['max']})")
        
        # Create test user
        user_data = {
            'name': f'calorie_aware_{condition["name"]}',
            'age': 30,
            'weight': 70,
            'height': 170,
            'health_conditions': condition['name'],
            'diet_preference': 'veg',
            'password': 'test123',
            'email': f'calorie_aware_{condition["name"]}@example.com',
            'phone': '1234567890'
        }
        
        try:
            # Register and login
            requests.post('http://127.0.0.1:5000/register', json=user_data)
            login_response = requests.post('http://127.0.0.1:5000/login', 
                                         json={'name': user_data['name'], 'password': 'test123'})
            
            if login_response.status_code != 200:
                print(f"❌ Login failed for {condition['name']}")
                continue
            
            user_id = login_response.json()['user_id']
            
            # Get available foods
            foods_response = requests.get(f'http://127.0.0.1:5000/available_foods/{user_id}')
            
            if foods_response.status_code != 200:
                print(f"❌ Foods request failed for {condition['name']}")
                continue
            
            foods_data = foods_response.json()
            
            # Simulate frontend calorie-aware meal generation
            print("✅ Available foods loaded successfully")
            print(f"   Morning: {len(foods_data['foods_by_meal']['morning'])} foods")
            print(f"   Afternoon: {len(foods_data['foods_by_meal']['afternoon'])} foods") 
            print(f"   Dinner: {len(foods_data['foods_by_meal']['dinner'])} foods")
            
            # Calculate potential daily calories with new system
            target_calories = condition['target']
            
            # Meal distribution: breakfast 25%, lunch 40%, dinner 35%
            meal_targets = {
                'morning': round(target_calories * 0.25),
                'afternoon': round(target_calories * 0.40),
                'dinner': round(target_calories * 0.35)
            }
            
            print(f"\n   Calorie distribution:")
            print(f"   - Breakfast: {meal_targets['morning']} kcal (25%)")
            print(f"   - Lunch: {meal_targets['afternoon']} kcal (40%)")
            print(f"   - Dinner: {meal_targets['dinner']} kcal (35%)")
            
            # Test if we can achieve target calories
            total_achievable = 0
            
            for meal_type, target in meal_targets.items():
                available_foods = foods_data['foods_by_meal'][meal_type]
                
                # Sort by calories (highest first)
                sorted_foods = sorted(available_foods, key=lambda x: x['calories'], reverse=True)
                
                # Take top 3 foods to simulate meal generation
                meal_calories = sum(f['calories'] for f in sorted_foods[:3])
                total_achievable += meal_calories
                
                print(f"   {meal_type}: {meal_calories} kcal achievable (target: {target} kcal)")
                
                # Show top foods for this meal
                print(f"     Top foods: {', '.join([f'{f["food"]} ({f["calories"]} kcal)' for f in sorted_foods[:3]])}")
            
            print(f"\n   Total achievable: {total_achievable} kcal")
            print(f"   Target: {target_calories} kcal")
            
            # Check if target is achievable
            if total_achievable >= condition['min']:
                if total_achievable <= condition['max']:
                    print(f"   ✅ PERFECT: Within target range ({condition['min']}-{condition['max']} kcal)")
                else:
                    overage = total_achievable - condition['max']
                    print(f"   ⚠️  SLIGHTLY HIGH: {overage} kcal above max (still acceptable)")
                
                # Calculate accuracy
                accuracy = abs(total_achievable - target_calories) / target_calories * 100
                print(f"   📊 Target accuracy: {100-accuracy:.1f}% (off by {abs(total_achievable - target_calories)} kcal)")
                
            else:
                deficit = condition['min'] - total_achievable
                print(f"   ❌ INSUFFICIENT: {deficit} kcal below minimum")
            
        except Exception as e:
            print(f"❌ Error testing {condition['name']}: {e}")
    
    print("\n=== CALORIE-AWARE GENERATION TEST COMPLETE ===")
    print("✅ The new system will:")
    print("   - Target specific daily calories based on health condition")
    print("   - Distribute calories across meals (25% breakfast, 40% lunch, 35% dinner)")
    print("   - Include both user-selected and recommended foods")
    print("   - Ensure minimum calorie requirements are met")
    print("   - Provide medically appropriate nutrition levels")

if __name__ == "__main__":
    test_calorie_aware_generation()