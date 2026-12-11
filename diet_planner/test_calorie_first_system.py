#!/usr/bin/env python3
"""
Test the calorie-first system to ensure no day goes below safe minimum calories
while still maintaining variety where possible
"""

import requests
import json
from collections import defaultdict

def test_calorie_first_system():
    print("=== TESTING CALORIE-FIRST VARIETY SYSTEM ===")
    
    # Test with diabetes condition
    user_data = {
        'name': 'calorie_first_test',
        'age': 30,
        'weight': 70,
        'height': 170,
        'health_conditions': 'diabetes',
        'diet_preference': 'veg',
        'password': 'test123',
        'email': 'calorie_first_test@example.com',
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
        
        # Simulate calorie-first algorithm
        print("\n3. Simulating calorie-first meal plan generation...")
        
        # Diabetes targets and minimums
        target_calories = 1650
        minimum_calories = 1500  # Medical minimum for diabetes
        
        meal_targets = {
            'morning': round(target_calories * 0.25),    # 412 cal
            'afternoon': round(target_calories * 0.40),  # 660 cal
            'dinner': round(target_calories * 0.35)      # 578 cal
        }
        
        meal_minimums = {
            'morning': round(minimum_calories * 0.25),   # 375 cal
            'afternoon': round(minimum_calories * 0.40), # 600 cal
            'dinner': round(minimum_calories * 0.35)     # 525 cal
        }
        
        print(f"   Daily target: {target_calories} kcal, minimum: {minimum_calories} kcal")
        print(f"   Meal targets: {meal_targets}")
        print(f"   Meal minimums: {meal_minimums}")
        
        # Track weekly food usage and calories
        days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
        weekly_used_foods = {
            'morning': set(),
            'afternoon': set(),
            'dinner': set()
        }
        
        weekly_plan = {}
        daily_calories = []
        days_meeting_minimum = 0
        
        # Generate 7 days with calorie-first approach
        for day_index, day in enumerate(days):
            day_meals = {}
            day_total_calories = 0
            
            print(f"\n   --- {day} (Day {day_index + 1}) ---")
            
            for meal_type in ['morning', 'afternoon', 'dinner']:
                meal_target = meal_targets[meal_type]
                meal_minimum = meal_minimums[meal_type]
                available_foods = foods_data['foods_by_meal'][meal_type]
                
                # Create prioritized food pools (calorie-first approach)
                unused_foods = [f for f in available_foods if f['food'] not in weekly_used_foods[meal_type]]
                used_foods = [f for f in available_foods if f['food'] in weekly_used_foods[meal_type]]
                
                # Sort by calories (highest first) for efficient calorie targeting
                food_pools = (
                    sorted(unused_foods, key=lambda x: x['calories'], reverse=True) +
                    sorted(used_foods, key=lambda x: x['calories'], reverse=True)
                )
                
                print(f"     {meal_type}: Target {meal_target} cal, minimum {meal_minimum} cal")
                print(f"       Available: {len(unused_foods)} unused, {len(used_foods)} used foods")
                
                # CALORIE-FIRST SELECTION
                selected_foods = []
                current_calories = 0
                
                # Phase 1: Meet minimum calorie requirement
                for food in food_pools:
                    if current_calories >= meal_minimum and len(selected_foods) >= 2:
                        break  # Minimum met with adequate foods
                    
                    if len(selected_foods) >= 3:
                        break  # Max foods per meal
                    
                    if food not in selected_foods:
                        selected_foods.append(food)
                        current_calories += food['calories']
                        weekly_used_foods[meal_type].add(food['food'])
                        
                        print(f"         Added {food['food']} ({food['calories']} cal) - Total: {current_calories} cal")
                        
                        # Check if minimum reached
                        if current_calories >= meal_minimum:
                            print(f"         ✅ Minimum {meal_minimum} cal reached")
                
                # Phase 2: Optimize toward target if possible
                if current_calories < meal_target:
                    remaining_target = meal_target - current_calories
                    print(f"         Optimizing toward target (+{remaining_target} cal needed)")
                    
                    for food in food_pools:
                        if len(selected_foods) >= 3:
                            break
                        
                        if food not in selected_foods and food['calories'] <= remaining_target * 1.2:
                            selected_foods.append(food)
                            current_calories += food['calories']
                            weekly_used_foods[meal_type].add(food['food'])
                            print(f"         Optimized: +{food['food']} ({food['calories']} cal) - Total: {current_calories} cal")
                            break
                
                day_meals[meal_type] = selected_foods
                day_total_calories += current_calories
                
                # Check meal adequacy
                meal_adequate = current_calories >= meal_minimum
                meal_status = "✅" if meal_adequate else "❌"
                meal_display = meal_type.replace('morning', 'breakfast').replace('afternoon', 'lunch')
                
                print(f"     {meal_status} {meal_display}: {current_calories} cal (min: {meal_minimum}, target: {meal_target}) - {len(selected_foods)} foods")
            
            weekly_plan[day] = day_meals
            daily_calories.append(day_total_calories)
            
            # Check daily adequacy
            day_adequate = day_total_calories >= minimum_calories
            day_status = "✅" if day_adequate else "❌"
            
            if day_adequate:
                days_meeting_minimum += 1
            
            print(f"     {day_status} {day} TOTAL: {day_total_calories} cal (min: {minimum_calories}, target: {target_calories})")
        
        # Analyze results
        print(f"\n4. Calorie Adequacy Analysis:")
        avg_daily_calories = sum(daily_calories) / len(daily_calories)
        min_daily_calories = min(daily_calories)
        max_daily_calories = max(daily_calories)
        
        print(f"   Target: {target_calories} kcal/day")
        print(f"   Minimum safe: {minimum_calories} kcal/day")
        print(f"   Average achieved: {avg_daily_calories:.0f} kcal/day")
        print(f"   Range: {min_daily_calories}-{max_daily_calories} kcal/day")
        print(f"   Days meeting minimum: {days_meeting_minimum}/7 ({days_meeting_minimum/7*100:.1f}%)")
        
        # Variety analysis
        print(f"\n5. Variety Analysis:")
        total_unique_foods = 0
        
        for meal_type in ['morning', 'afternoon', 'dinner']:
            unique_count = len(weekly_used_foods[meal_type])
            total_unique_foods += unique_count
            meal_display = meal_type.replace('morning', 'breakfast').replace('afternoon', 'lunch')
            print(f"   {meal_display}: {unique_count} unique foods")
        
        print(f"   Total unique foods: {total_unique_foods}")
        
        # Overall assessment
        print(f"\n6. Overall Assessment:")
        
        if days_meeting_minimum == 7:
            print("   ✅ EXCELLENT SAFETY: All days meet minimum calorie requirements")
        elif days_meeting_minimum >= 5:
            print("   ✅ GOOD SAFETY: Most days meet minimum requirements")
        else:
            print("   ❌ SAFETY CONCERN: Multiple days below minimum calories")
        
        if min_daily_calories >= minimum_calories:
            print("   ✅ NO DANGEROUS DAYS: All days above medical minimum")
        else:
            dangerous_days = sum(1 for cal in daily_calories if cal < minimum_calories)
            print(f"   ⚠️  {dangerous_days} DANGEROUS DAYS: Below medical minimum")
        
        if total_unique_foods >= 15:
            print("   ✅ EXCELLENT VARIETY: High food diversity maintained")
        elif total_unique_foods >= 10:
            print("   ✅ GOOD VARIETY: Adequate food diversity")
        else:
            print("   ⚠️  LIMITED VARIETY: Variety sacrificed for calorie adequacy")
        
        # Success criteria
        success_rate = (days_meeting_minimum / 7) * 100
        safety_achieved = min_daily_calories >= minimum_calories
        
        print(f"\n✅ CALORIE-FIRST SYSTEM TEST COMPLETE")
        print(f"Results:")
        print(f"   - {success_rate:.1f}% of days meet minimum calories")
        print(f"   - Lowest day: {min_daily_calories} kcal (vs {minimum_calories} minimum)")
        print(f"   - Average: {avg_daily_calories:.0f} kcal/day")
        print(f"   - Variety: {total_unique_foods} unique foods")
        print(f"   - Safety: {'✅ SAFE' if safety_achieved else '❌ UNSAFE'}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_calorie_first_system()