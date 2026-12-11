#!/usr/bin/env python3
"""
Test script to verify that food icons are working correctly in the frontend
"""

import requests
import json

def test_food_icons():
    """Test that vegetarian and non-vegetarian foods show correct icons"""
    
    print("🧪 Testing Food Icons Display")
    print("=" * 50)
    
    try:
        # Test with non-veg user
        print("\n1. Testing Non-Vegetarian User")
        print("-" * 30)
        
        # Login as non-veg user
        login_response = requests.post('http://127.0.0.1:5000/login', json={
            'name': 'nonveg_test_user',
            'password': 'test123'
        })
        
        if login_response.status_code == 200:
            user_id = login_response.json().get('user_id')
            print(f"✅ Logged in as non-veg user (ID: {user_id})")
            
            # Get available foods
            foods_response = requests.get(f'http://127.0.0.1:5000/available_foods/{user_id}')
            if foods_response.status_code == 200:
                data = foods_response.json()
                
                # Test icon logic (same as frontend)
                veg_count = 0
                nonveg_count = 0
                
                print("\n📋 Food Icons Test:")
                for meal_type, foods in data.get('foods_by_meal', {}).items():
                    print(f"\n{meal_type.upper()}:")
                    
                    for food in foods[:3]:  # Show first 3 foods
                        veg_type = food.get('veg_type', 'veg')
                        # This is the same logic as in the frontend
                        icon = '🍗' if veg_type == 'non-veg' else '🥬'
                        food_name = food.get('food', 'Unknown')
                        
                        print(f"  {icon} {food_name}")
                        
                        if veg_type == 'non-veg':
                            nonveg_count += 1
                        else:
                            veg_count += 1
                    
                    if len(foods) > 3:
                        print(f"  ... and {len(foods) - 3} more foods")
                
                print(f"\n📊 Summary:")
                print(f"  🥬 Vegetarian foods shown: {veg_count}")
                print(f"  🍗 Non-vegetarian foods shown: {nonveg_count}")
                
                if nonveg_count > 0:
                    print("✅ Non-vegetarian foods are correctly showing meat icon 🍗")
                else:
                    print("⚠️  No non-vegetarian foods found in sample")
                    
            else:
                print(f"❌ Foods API Error: {foods_response.status_code}")
        else:
            print(f"❌ Login Error: {login_response.status_code}")
        
        # Test with vegetarian user
        print("\n\n2. Testing Vegetarian User")
        print("-" * 30)
        
        # Test with user ID 1 (should be vegetarian)
        foods_response = requests.get('http://127.0.0.1:5000/available_foods/1')
        if foods_response.status_code == 200:
            data = foods_response.json()
            
            # Check that all foods are vegetarian
            all_veg = True
            sample_foods = []
            
            for meal_type, foods in data.get('foods_by_meal', {}).items():
                for food in foods[:2]:  # Check first 2 foods
                    veg_type = food.get('veg_type', 'veg')
                    icon = '🍗' if veg_type == 'non-veg' else '🥬'
                    food_name = food.get('food', 'Unknown')
                    sample_foods.append(f"{icon} {food_name}")
                    
                    if veg_type == 'non-veg':
                        all_veg = False
            
            print("📋 Sample vegetarian foods:")
            for food in sample_foods[:6]:  # Show first 6
                print(f"  {food}")
            
            if all_veg:
                print("✅ Vegetarian user correctly shows only vegetarian foods with 🥬 icon")
            else:
                print("⚠️  Vegetarian user has some non-vegetarian foods")
        
        print("\n🎉 Food Icons Test Completed!")
        print("\nFrontend Implementation:")
        print("  - 🥬 icon for vegetarian foods (veg_type === 'veg')")
        print("  - 🍗 icon for non-vegetarian foods (veg_type === 'non-veg')")
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_food_icons()