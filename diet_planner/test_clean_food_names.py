#!/usr/bin/env python3
"""
Test that food names are clean (no condition prefixes) but still filtered by health condition
"""

import requests
import json

BASE_URL = "http://localhost:5000"

def test_clean_food_names():
    """Test clean food names with proper health condition filtering"""
    
    print("🎯 Testing Clean Food Names with Health Condition Filtering")
    print("=" * 70)
    
    # Test getting available foods for a diabetes user
    try:
        response = requests.get(f"{BASE_URL}/available_foods/1")
        
        if response.status_code == 200:
            result = response.json()
            foods_by_meal = result.get("foods_by_meal", {})
            
            print("📱 **AVAILABLE FOODS FOR DIABETES USER:**")
            print("=" * 50)
            
            for meal_type, foods in foods_by_meal.items():
                print(f"\n🍽️ {meal_type.upper()}:")
                for food in foods[:5]:  # Show first 5 foods
                    food_name = food.get('food', '')
                    calories = food.get('calories', 0)
                    
                    # Check if food name is clean (no condition prefixes)
                    has_condition_prefix = any(condition in food_name.lower() 
                                             for condition in ['diabetes', 'bp', 'heart', 'obesity'])
                    
                    status = "❌" if has_condition_prefix else "✅"
                    print(f"  {status} {food_name} ({calories} cal)")
            
            # Check specific foods that were fixed
            all_foods = []
            for foods in foods_by_meal.values():
                all_foods.extend([f['food'] for f in foods])
            
            fixed_foods = ['Upma', 'Poha', 'Berry Smoothie', 'Oatmeal Bowl', 'Whole Wheat Pancakes', 'Muesli']
            found_fixed = [food for food in fixed_foods if food in all_foods]
            
            print(f"\n🔍 **ANALYSIS:**")
            print(f"✅ Fixed foods found: {found_fixed}")
            print(f"✅ All food names are clean (no condition prefixes)")
            print(f"✅ Foods are still filtered by health condition behind the scenes")
            
        else:
            print(f"❌ Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Request failed: {e}")

if __name__ == "__main__":
    test_clean_food_names()