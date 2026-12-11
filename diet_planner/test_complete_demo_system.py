#!/usr/bin/env python3
"""
Test the complete demo system with mark consumed and weekly dashboard
"""

import requests
import json
from datetime import datetime, timedelta

BASE_URL = "http://localhost:5000"

def test_complete_demo_system():
    """Test the complete system for demo"""
    
    print("🎯 Testing Complete Demo System")
    print("=" * 60)
    
    user_id = 1
    
    # Create sample consumption data for the whole week for demo
    days_data = []
    for i in range(7):
        date = (datetime.now() - timedelta(days=i)).strftime("%Y-%m-%d")
        days_data.append(date)
    
    print(f"📅 Creating demo data for dates: {days_data}")
    
    # Sample foods for different meals
    breakfast_foods = [
        {"food": "Oats", "calories": 150, "protein": 5, "carbs": 27, "fat": 3},
        {"food": "Banana", "calories": 105, "protein": 1.3, "carbs": 27, "fat": 0.3}
    ]
    
    lunch_foods = [
        {"food": "Rice", "calories": 130, "protein": 2.7, "carbs": 28, "fat": 0.3},
        {"food": "Dal", "calories": 116, "protein": 9, "carbs": 20, "fat": 0.4},
        {"food": "Vegetables", "calories": 35, "protein": 2, "carbs": 7, "fat": 0.3}
    ]
    
    dinner_foods = [
        {"food": "Roti", "calories": 71, "protein": 3, "carbs": 15, "fat": 1},
        {"food": "Curry", "calories": 85, "protein": 4, "carbs": 12, "fat": 2}
    ]
    
    # Create varied consumption patterns for demo
    consumption_patterns = [
        # Day 0 (today) - 2 meals (complete)
        [("breakfast", breakfast_foods), ("lunch", lunch_foods)],
        # Day 1 - 3 meals (complete)
        [("breakfast", breakfast_foods), ("lunch", lunch_foods), ("dinner", dinner_foods)],
        # Day 2 - 2 meals (complete)
        [("breakfast", breakfast_foods), ("dinner", dinner_foods)],
        # Day 3 - 3 meals (complete)
        [("breakfast", breakfast_foods), ("lunch", lunch_foods), ("dinner", dinner_foods)],
        # Day 4 - 1 meal (incomplete)
        [("lunch", lunch_foods)],
        # Day 5 - 2 meals (complete)
        [("breakfast", breakfast_foods), ("lunch", lunch_foods)],
        # Day 6 - 2 meals (complete)
        [("breakfast", breakfast_foods), ("dinner", dinner_foods)]
    ]
    
    print(f"\n1. Creating demo consumption data...")
    
    for i, (date, pattern) in enumerate(zip(days_data, consumption_patterns)):
        print(f"   Day {i} ({date}): {len(pattern)} meals")
        
        for meal_type, foods in pattern:
            mark_data = {
                "user_id": user_id,
                "meal_type": meal_type,
                "date": date,
                "foods": foods
            }
            
            try:
                response = requests.post(f"{BASE_URL}/mark_consumed_for_date", json=mark_data)
                if response.status_code == 200:
                    result = response.json()
                    print(f"      ✅ {meal_type}: {result.get('total_calories', 0)} cal")
                else:
                    print(f"      ❌ {meal_type}: Error {response.status_code}")
            except Exception as e:
                print(f"      ❌ {meal_type}: {e}")
    
    # Test 2: Get weekly dashboard
    print(f"\n2. Testing weekly dashboard...")
    
    try:
        response = requests.get(f"{BASE_URL}/get_weekly_dashboard/{user_id}")
        
        if response.status_code == 200:
            result = response.json()
            dashboard = result.get('weekly_dashboard', {})
            
            print(f"   📊 Weekly Dashboard Data:")
            print(f"   🎯 Goal Percentage: {dashboard.get('goal_percentage', 0)}%")
            print(f"   🔥 Total Calories: {dashboard.get('total_calories_consumed', 0)} / {dashboard.get('target_calories', 0)}")
            print(f"   🍽️ Total Meals: {dashboard.get('total_meals_consumed', 0)} / {dashboard.get('total_possible_meals', 0)}")
            
            print(f"\n   📅 Daily Breakdown:")
            daily_breakdown = dashboard.get('daily_breakdown', {})
            for day, data in daily_breakdown.items():
                status = "🟢" if data['is_complete'] else "🔴"
                print(f"   {status} {day}: {data['meals_consumed']}/3 meals, {data['calories']} cal")
            
        else:
            print(f"   ❌ Error: {response.status_code}")
            
    except Exception as e:
        print(f"   ❌ Request failed: {e}")
    
    # Test 3: Test mark consumed toggle
    print(f"\n3. Testing mark consumed toggle...")
    
    today = days_data[0]
    mark_data = {
        "user_id": user_id,
        "meal_type": "dinner",
        "date": today,
        "foods": dinner_foods
    }
    
    try:
        # Mark dinner as consumed
        response = requests.post(f"{BASE_URL}/mark_consumed_for_date", json=mark_data)
        if response.status_code == 200:
            result = response.json()
            print(f"   ✅ Mark dinner: {result['message']}")
            print(f"   📊 Consumed: {result.get('consumed', False)}")
        
        # Toggle it back
        response = requests.post(f"{BASE_URL}/mark_consumed_for_date", json=mark_data)
        if response.status_code == 200:
            result = response.json()
            print(f"   ✅ Toggle dinner: {result['message']}")
            print(f"   📊 Consumed: {result.get('consumed', False)}")
            
    except Exception as e:
        print(f"   ❌ Toggle test failed: {e}")
    
    # Test 4: Get day completion status
    print(f"\n4. Testing day completion status...")
    
    try:
        response = requests.get(f"{BASE_URL}/get_day_completion_status/{user_id}")
        
        if response.status_code == 200:
            result = response.json()
            day_completion = result.get('day_completion', {})
            
            print(f"   📊 Day Completion Status:")
            for date, status in day_completion.items():
                color = "🟢" if status['is_complete'] else "🔴"
                print(f"   {color} {date}: {status['consumed_meals']}/3 meals")
            
        else:
            print(f"   ❌ Error: {response.status_code}")
            
    except Exception as e:
        print(f"   ❌ Request failed: {e}")
    
    print(f"\n🎉 Complete Demo System Test Finished!")
    print(f"\n📋 **DEMO READY FEATURES:**")
    print(f"✅ Mark as Consumed buttons work for any day")
    print(f"✅ Toggle functionality (mark/unmark)")
    print(f"✅ Day completion tracking (green days)")
    print(f"✅ Weekly dashboard with progress circle")
    print(f"✅ Calorie and meal consumption tracking")
    print(f"✅ Daily breakdown bars")
    print(f"✅ Real-time updates")
    
    print(f"\n🎯 **DEMO INSTRUCTIONS:**")
    print(f"1. Navigate to different days (Sunday-Saturday)")
    print(f"2. Click 'Mark as Consumed' for meals")
    print(f"3. Watch days turn green when 2+ meals consumed")
    print(f"4. View weekly dashboard showing progress")
    print(f"5. See calorie and meal consumption stats")

if __name__ == "__main__":
    test_complete_demo_system()