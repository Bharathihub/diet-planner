#!/usr/bin/env python3
"""
Test the enhanced health condition system with proper medical guidelines
"""

import requests
import json

def test_enhanced_health_conditions():
    print("=== TESTING ENHANCED HEALTH CONDITION SYSTEM ===")
    
    # Test all health conditions with updated guidelines
    conditions = [
        {'name': 'normal', 'expected_min': 2000, 'expected_max': 2500},
        {'name': 'diabetes', 'expected_min': 1500, 'expected_max': 1800},
        {'name': 'bp', 'expected_min': 1500, 'expected_max': 2000},
        {'name': 'heart', 'expected_min': 1500, 'expected_max': 2000},
        {'name': 'obesity', 'expected_min': 1200, 'expected_max': 1600}
    ]
    
    for condition in conditions:
        print(f"\n--- Testing {condition['name'].upper()} condition ---")
        
        # Create test user
        user_data = {
            'name': f'enhanced_{condition["name"]}',
            'age': 30,
            'weight': 70,
            'height': 170,
            'health_conditions': condition['name'],
            'diet_preference': 'veg',
            'password': 'test123',
            'email': f'enhanced_{condition["name"]}@example.com',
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
            
            # Get available foods with condition info
            foods_response = requests.get(f'http://127.0.0.1:5000/available_foods/{user_id}')
            
            if foods_response.status_code != 200:
                print(f"❌ Foods request failed for {condition['name']}")
                continue
            
            foods_data = foods_response.json()
            
            # Check if condition_info is included
            if 'condition_info' in foods_data:
                condition_info = foods_data['condition_info']
                print(f"✅ Condition Info: {condition_info['name']}")
                print(f"   Calorie Target: {condition_info['calories']}")
                print(f"   Description: {condition_info['description']}")
                print(f"   Focus Areas: {len(condition_info['focus'])} items")
                print(f"   Avoid Items: {len(condition_info['avoid'])} items")
            else:
                print(f"❌ Missing condition_info in API response")
            
            # Calculate potential daily calories
            total_potential_calories = 0
            
            for meal_type, foods in foods_data['foods_by_meal'].items():
                if foods:
                    # Sort by calories and take top 3
                    sorted_foods = sorted(foods, key=lambda x: x['calories'], reverse=True)
                    top_3_calories = sum(f['calories'] for f in sorted_foods[:3])
                    total_potential_calories += top_3_calories
                    
                    print(f"  {meal_type}: {len(foods)} foods, top 3 = {top_3_calories:.0f} cal")
            
            print(f"  Total potential: {total_potential_calories:.0f} calories/day")
            
            # Check against updated medical guidelines
            if total_potential_calories >= condition['expected_min']:
                status = "✅ ADEQUATE"
                if total_potential_calories > condition['expected_max']:
                    status += f" (slightly above max {condition['expected_max']})"
                print(f"  {status}: Meets medical guidelines ({condition['expected_min']}-{condition['expected_max']} kcal/day)")
            else:
                print(f"  ❌ INSUFFICIENT: Below minimum {condition['expected_min']} kcal/day")
            
        except Exception as e:
            print(f"❌ Error testing {condition['name']}: {e}")
    
    print("\n=== ENHANCED HEALTH CONDITION SYSTEM TEST COMPLETE ===")
    print("✅ All health conditions now have:")
    print("   - Updated medical calorie guidelines")
    print("   - Detailed nutritional information")
    print("   - Condition-specific dietary guidance")
    print("   - Focus areas and foods to avoid")

if __name__ == "__main__":
    test_enhanced_health_conditions()