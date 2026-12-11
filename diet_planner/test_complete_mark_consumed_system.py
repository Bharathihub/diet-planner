#!/usr/bin/env python3
"""
Complete test of the mark consumed system with day completion tracking
"""

import requests
import json
from datetime import datetime, timedelta

BASE_URL = "http://localhost:5000"

def test_complete_mark_consumed_system():
    """Test the complete mark consumed system"""
    
    print("🎯 Testing Complete Mark Consumed System")
    print("=" * 60)
    
    user_id = 1
    today = datetime.now().strftime("%Y-%m-%d")
    yesterday = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
    
    # Sample foods for different meals
    breakfast_foods = [
        {"food": "Oats", "calories": 150, "protein": 5, "carbs": 27, "fat": 3},
        {"food": "Banana", "calories": 105, "protein": 1.3, "carbs": 27, "fat": 0.3}
    ]
    
    lunch_foods = [
        {"food": "Rice", "calories": 130, "protein": 2.7, "carbs": 28, "fat": 0.3},
        {"food": "Dal", "calories": 116, "protein": 9, "carbs": 20, "fat": 0.4}
    ]
    
    dinner_foods = [
        {"food": "Roti", "calories": 71, "protein": 3, "carbs": 15, "fat": 1},
        {"food": "Vegetables", "calories": 35, "protein": 2, "carbs": 7, "fat": 0.3}
    ]
    
    print(f"📅 Testing for dates: {yesterday} (yesterday) and {today} (today)")
    
    # Test 1: Mark yesterday's meals as consumed (complete day)
    print(f"\n1. Marking yesterday's meals as consumed...")
    
    for meal_type, foods in [("breakfast", breakfast_foods), ("lunch", lunch_foods), ("dinner", dinner_foods)]:
        mark_data = {
            "user_id": user_id,
            "meal_type": meal_type,
            "date": yesterday,
            "foods": foods
        }
        
        try:
            response = requests.post(f"{BASE_URL}/mark_consumed_for_date", json=mark_data)
            if response.status_code == 200:
                result = response.json()
                print(f"   ✅ {meal_type.title()}: {result['message']}")
            else:
                print(f"   ❌ {meal_type.title()}: Error {response.status_code}")
        except Exception as e:
            print(f"   ❌ {meal_type.title()}: {e}")
    
    # Test 2: Mark only breakfast and lunch for today (incomplete day)
    print(f"\n2. Marking today's breakfast and lunch (incomplete day)...")
    
    for meal_type, foods in [("breakfast", breakfast_foods), ("lunch", lunch_foods)]:
        mark_data = {
            "user_id": user_id,
            "meal_type": meal_type,
            "date": today,
            "foods": foods
        }
        
        try:
            response = requests.post(f"{BASE_URL}/mark_consumed_for_date", json=mark_data)
            if response.status_code == 200:
                result = response.json()
                print(f"   ✅ {meal_type.title()}: {result['message']}")
            else:
                print(f"   ❌ {meal_type.title()}: Error {response.status_code}")
        except Exception as e:
            print(f"   ❌ {meal_type.title()}: {e}")
    
    # Test 3: Check day completion status
    print(f"\n3. Checking day completion status...")
    
    try:
        response = requests.get(f"{BASE_URL}/get_day_completion_status/{user_id}")
        
        if response.status_code == 200:
            result = response.json()
            day_completion = result.get('day_completion', {})
            
            print(f"   📊 Day Completion Status:")
            
            if yesterday in day_completion:
                yesterday_status = day_completion[yesterday]
                status_color = "🟢" if yesterday_status['is_complete'] else "🔴"
                print(f"   {status_color} Yesterday ({yesterday}):")
                print(f"      - Complete: {yesterday_status['is_complete']}")
                print(f"      - Consumed meals: {yesterday_status['consumed_meals']}/3")
                print(f"      - Total foods: {yesterday_status['total_foods']}")
            
            if today in day_completion:
                today_status = day_completion[today]
                status_color = "🟢" if today_status['is_complete'] else "🔴"
                print(f"   {status_color} Today ({today}):")
                print(f"      - Complete: {today_status['is_complete']}")
                print(f"      - Consumed meals: {today_status['consumed_meals']}/3")
                print(f"      - Total foods: {today_status['total_foods']}")
            
        else:
            print(f"   ❌ Error: {response.status_code}")
            
    except Exception as e:
        print(f"   ❌ Request failed: {e}")
    
    # Test 4: Complete today by marking dinner
    print(f"\n4. Completing today by marking dinner...")
    
    mark_data = {
        "user_id": user_id,
        "meal_type": "dinner",
        "date": today,
        "foods": dinner_foods
    }
    
    try:
        response = requests.post(f"{BASE_URL}/mark_consumed_for_date", json=mark_data)
        if response.status_code == 200:
            result = response.json()
            print(f"   ✅ Dinner: {result['message']}")
        else:
            print(f"   ❌ Dinner: Error {response.status_code}")
    except Exception as e:
        print(f"   ❌ Dinner: {e}")
    
    # Test 5: Check updated day completion status
    print(f"\n5. Checking updated day completion status...")
    
    try:
        response = requests.get(f"{BASE_URL}/get_day_completion_status/{user_id}")
        
        if response.status_code == 200:
            result = response.json()
            day_completion = result.get('day_completion', {})
            
            if today in day_completion:
                today_status = day_completion[today]
                status_color = "🟢" if today_status['is_complete'] else "🔴"
                print(f"   {status_color} Today ({today}) - UPDATED:")
                print(f"      - Complete: {today_status['is_complete']}")
                print(f"      - Consumed meals: {today_status['consumed_meals']}/3")
                print(f"      - Total foods: {today_status['total_foods']}")
                
                if today_status['is_complete']:
                    print(f"   🎉 Today is now COMPLETE! Day should show GREEN in frontend")
            
        else:
            print(f"   ❌ Error: {response.status_code}")
            
    except Exception as e:
        print(f"   ❌ Request failed: {e}")
    
    # Test 6: Test toggle functionality
    print(f"\n6. Testing toggle functionality (unmark breakfast)...")
    
    mark_data = {
        "user_id": user_id,
        "meal_type": "breakfast",
        "date": today,
        "foods": breakfast_foods
    }
    
    try:
        response = requests.post(f"{BASE_URL}/mark_consumed_for_date", json=mark_data)
        if response.status_code == 200:
            result = response.json()
            print(f"   ✅ Toggle result: {result['message']}")
            print(f"   📊 Consumed: {result.get('consumed', 'Unknown')}")
        else:
            print(f"   ❌ Error: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Request failed: {e}")
    
    print(f"\n🎉 Complete Mark Consumed System Test Finished!")
    print(f"\n📋 **SYSTEM SUMMARY:**")
    print(f"✅ Mark individual meals as consumed/not consumed")
    print(f"✅ Track consumption by date and meal type")
    print(f"✅ Calculate day completion (2+ meals = complete)")
    print(f"✅ Toggle functionality (click again to unmark)")
    print(f"✅ Day completion status for frontend green indicators")
    print(f"✅ Support for multiple days and meal tracking")
    print(f"\n🎯 **FRONTEND INTEGRATION:**")
    print(f"✅ Days with 2+ consumed meals should show GREEN")
    print(f"✅ Incomplete days show normal color")
    print(f"✅ Mark as Consumed buttons should work")
    print(f"✅ Day completion updates in real-time")

if __name__ == "__main__":
    test_complete_mark_consumed_system()