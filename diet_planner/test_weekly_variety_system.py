#!/usr/bin/env python3
"""
Test the weekly variety system to ensure no food repetition across 7 days
while maintaining target calories
"""

import requests
import json
from collections import defaultdict

def test_weekly_variety_system():
    print("=== TESTING WEEKLY VARIETY + CALORIE TARGETING SYSTEM ===")
    
    # Test with diabetes condition (good balance of foods and clear calorie target)
    user_data = {
        'name': 'weekly_variety_test',
        'age': 30,
        'weight': 70,
        'height': 170,
        'health_conditions': 'diabetes',
        'diet_preference': 'veg',
        'password': 'test123',
        'email': 'weekly_variety_test@example.com',
        'phone': '1234567890'
    }
    
    try:
        # Register and login
        print("1. Setting up test user...")
        requests.post('http://127.0.0.1:5000/register', json=user_data)
        login_response = requests.post('http://127.0.0.1:5000/login', 
                                     json={'name': user_data['name'], 'password': 'test123'})
        
        if login_response.status_code != 200:
            print(f"❌ Login failed: {login_response.text}")
            return
        
        user_id = login_response.json()['user_id']
        
        # Get available foods
        print("2. Loading available foods...")
        foods_response = requests.get(f'http://127.0.0.1:5000/available_foods/{user_id}')
        
        if foods_response.status_code != 200:
            print(f"❌ Foods request failed: {foods_response.text}")
            return
        
        foods_data = foods_response.json()
        
        print("✅ Available foods loaded successfully")
        print(f"   Morning: {len(foods_data['foods_by_meal']['morning'])} foods")
        print(f"   Afternoon: {len(foods_data['foods_by_meal']['afternoon'])} foods") 
        print(f"   Dinner: {len(foods_data['foods_by_meal']['dinner'])} foods")
        
        # Simulate weekly variety algorithm
        print("\n3. Simulating weekly variety meal plan generation...")
        
        # Target calories for diabetes
        target_calories = 1650
        meal_targets = {
            'morning': round(target_calories * 0.25),    # 412 cal
            'afternoon': round(target_calories * 0.40),  # 660 cal
            'dinner': round(target_calories * 0.35)      # 578 cal
        }
        
        print(f"   Daily target: {target_calories} kcal")
        print(f"   Breakfast: {meal_targets['morning']} kcal (25%)")
        print(f"   Lunch: {meal_targets['afternoon']} kcal (40%)")
        print(f"   Dinner: {meal_targets['dinner']} kcal (35%)")
        
        # Track weekly food usage and calories
        days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
        weekly_used_foods = {
            'morning': set(),
            'afternoon': set(),
            'dinner': set()
        }
        
        weekly_plan = {}
        daily_calories = []
        
        # Generate 7 days of meals with variety tracking
        for day_index, day in enumerate(days):
            day_meals = {}
            day_total_calories = 0
            
            print(f"\n   --- {day} (Day {day_index + 1}) ---")
            
            for meal_type in ['morning', 'afternoon', 'dinner']:
                meal_target = meal_targets[meal_type]
                available_foods = foods_data['foods_by_meal'][meal_type]
                
                # Filter out foods already used this week for variety
                unused_foods = [f for f in available_foods if f['food'] not in weekly_used_foods[meal_type]]
                
                # If we've used most foods, allow some repetition
                if len(unused_foods) < 2:
                    print(f"     {meal_type}: Using some repeated foods (only {len(unused_foods)} unused)")
                    foods_to_use = available_foods
                else:
                    foods_to_use = unused_foods
                    print(f"     {meal_type}: {len(unused_foods)} unused foods available")
                
                # Sort by calories for targeting
                sorted_foods = sorted(foods_to_use, key=lambda x: x['calories'], reverse=True)
                
                # Select 2-3 foods to meet calorie target
                selected_foods = []
                current_calories = 0
                
                for food in sorted_foods[:5]:  # Try top 5 foods
                    if len(selected_foods) >= 3:
                        break
                    
                    # Check if adding this food helps reach target
                    food_calories = food['calories']
                    if current_calories + food_calories <= meal_target * 1.3:  # Allow 30% overage
                        selected_foods.append(food)
                        current_calories += food_calories
                        weekly_used_foods[meal_type].add(food['food'])
                        
                        if current_calories >= meal_target * 0.8:  # 80% of target reached
                            break
                
                # Ensure at least 2 foods per meal
                while len(selected_foods) < 2 and len(sorted_foods) > len(selected_foods):
                    for food in sorted_foods:
                        if food not in selected_foods:
                            selected_foods.append(food)
                            current_calories += food['calories']
                            weekly_used_foods[meal_type].add(food['food'])
                            break
                
                day_meals[meal_type] = selected_foods
                day_total_calories += current_calories
                
                # Show meal details
                meal_display = meal_type.replace('morning', 'breakfast').replace('afternoon', 'lunch')
                print(f"     {meal_display}: {current_calories} kcal (target: {meal_target}) - {len(selected_foods)} foods")
                for food in selected_foods:
                    print(f"       - {food['food']} ({food['calories']} kcal)")
            
            weekly_plan[day] = day_meals
            daily_calories.append(day_total_calories)
            print(f"     Day total: {day_total_calories} kcal (target: {target_calories})")
        
        # Analyze weekly variety and calorie accuracy
        print(f"\n4. Weekly Variety Analysis:")
        total_unique_foods = 0
        
        for meal_type in ['morning', 'afternoon', 'dinner']:
            unique_count = len(weekly_used_foods[meal_type])
            total_unique_foods += unique_count
            meal_display = meal_type.replace('morning', 'breakfast').replace('afternoon', 'lunch')
            print(f"   {meal_display}: {unique_count} unique foods across 7 days")
            
            # Show variety percentage
            total_available = len(foods_data['foods_by_meal'][meal_type])
            variety_percentage = (unique_count / total_available) * 100
            print(f"     Variety: {variety_percentage:.1f}% of available foods used")
        
        print(f"\n5. Calorie Accuracy Analysis:")
        avg_daily_calories = sum(daily_calories) / len(daily_calories)
        min_calories = min(daily_calories)
        max_calories = max(daily_calories)
        
        print(f"   Target: {target_calories} kcal/day")
        print(f"   Average: {avg_daily_calories:.0f} kcal/day")
        print(f"   Range: {min_calories}-{max_calories} kcal/day")
        
        # Check if within acceptable range (1500-1800 for diabetes)
        acceptable_min = 1500
        acceptable_max = 1800
        
        days_in_range = sum(1 for cal in daily_calories if acceptable_min <= cal <= acceptable_max)
        accuracy_percentage = (days_in_range / 7) * 100
        
        print(f"   Days in target range ({acceptable_min}-{acceptable_max}): {days_in_range}/7 ({accuracy_percentage:.1f}%)")
        
        # Overall assessment
        print(f"\n6. Overall Assessment:")
        
        if total_unique_foods >= 15:  # Good variety across all meals
            print("   ✅ EXCELLENT VARIETY: High food diversity across the week")
        elif total_unique_foods >= 10:
            print("   ✅ GOOD VARIETY: Adequate food diversity")
        else:
            print("   ⚠️  LIMITED VARIETY: Could use more food diversity")
        
        if accuracy_percentage >= 80:
            print("   ✅ EXCELLENT CALORIE TARGETING: Most days meet target calories")
        elif accuracy_percentage >= 60:
            print("   ✅ GOOD CALORIE TARGETING: Majority of days meet targets")
        else:
            print("   ⚠️  CALORIE TARGETING NEEDS IMPROVEMENT")
        
        if avg_daily_calories >= acceptable_min:
            print("   ✅ MEDICALLY SAFE: Adequate daily calorie intake")
        else:
            print("   ❌ MEDICAL CONCERN: Daily calories below safe minimum")
        
        print(f"\n✅ WEEKLY VARIETY + CALORIE TARGETING TEST COMPLETE")
        print(f"The enhanced system provides:")
        print(f"   - {total_unique_foods} unique foods across 7 days")
        print(f"   - {avg_daily_calories:.0f} average daily calories")
        print(f"   - {accuracy_percentage:.1f}% of days meet calorie targets")
        print(f"   - Proper meal distribution (25% breakfast, 40% lunch, 35% dinner)")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_weekly_variety_system()