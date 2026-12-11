#!/usr/bin/env python3
"""
Test script to verify that all food instructions are complete recipes
"""

import sys
sys.path.append('.')

def test_recipe_completeness():
    """Test that recipes are complete and detailed"""
    
    # Import here to avoid issues
    from chatbot_new import generate_recipe_response_fixed
    
    # Test data
    current_day = "Friday"
    user_condition = "bp"
    
    # Test meal plan with various foods
    meal_plan = {
        "Friday": {
            "morning": [
                {"food": "Oats"},
                {"food": "Steamed Spinach"}, 
                {"food": "Boiled Egg"}
            ],
            "afternoon": [
                {"food": "Chicken"},
                {"food": "Rice"},
                {"food": "Mixed Steamed Vegetables"}
            ],
            "dinner": [
                {"food": "Quinoa"},
                {"food": "Sautéed Spinach"},
                {"food": "Tofu Curry"}
            ]
        }
    }
    
    print("🧪 Testing Recipe Completeness")
    print("=" * 50)
    
    # Test breakfast
    print("\n📝 Test 1: Breakfast Recipe")
    message = "Help me cook Friday breakfast foods"
    response = generate_recipe_response_fixed(message, current_day, meal_plan, user_condition)
    
    # Check if response contains complete recipes
    complete_recipe_indicators = [
        "COMPLETE RECIPE:",
        "1. Take",
        "2. ",
        "3. ",
        "10. ",
        "11. ",
        "12. "
    ]
    
    found_indicators = []
    for indicator in complete_recipe_indicators:
        if indicator in response:
            found_indicators.append(indicator)
    
    print(f"✅ Found {len(found_indicators)}/{len(complete_recipe_indicators)} recipe completeness indicators")
    
    # Check specific foods
    foods_to_check = ["Oats", "Steamed Spinach", "Boiled Egg"]
    for food in foods_to_check:
        if food in response:
            print(f"✅ {food} recipe included")
            # Check if it has multiple steps
            food_section = response[response.find(food):response.find(food) + 500]
            step_count = food_section.count("\n")
            if step_count > 5:
                print(f"   📋 {food} has detailed steps ({step_count} lines)")
            else:
                print(f"   ⚠️  {food} might be too brief ({step_count} lines)")
    
    print("\n" + "=" * 50)
    print("📋 Sample Recipe Output:")
    print("-" * 30)
    
    # Show a portion of the response
    lines = response.split('\n')
    for i, line in enumerate(lines[:25]):  # Show first 25 lines
        print(f"{i+1:2d}. {line}")
    
    if len(lines) > 25:
        print(f"... and {len(lines) - 25} more lines")
    
    print("\n✅ Recipe completeness test completed!")
    
    # Test specific food instructions
    print("\n🔍 Testing Individual Food Instructions:")
    print("-" * 40)
    
    # Import the chatbot module to check
    import chatbot_new
    import inspect
    
    # Get the source code to find food_instructions
    source = inspect.getsource(chatbot_new.generate_recipe_response_fixed)
    
    # Count foods with "COMPLETE RECIPE:" vs brief instructions
    complete_count = source.count("COMPLETE RECIPE:")
    brief_count = source.count("'instruction': '") - complete_count
    
    print(f"📊 Recipe Analysis:")
    print(f"   ✅ Complete recipes: {complete_count}")
    print(f"   ⚠️  Brief instructions: {brief_count}")
    
    if complete_count > brief_count:
        print("🎉 Most recipes are now complete!")
    else:
        print("⚠️  Still need to update more recipes")

if __name__ == "__main__":
    test_recipe_completeness()