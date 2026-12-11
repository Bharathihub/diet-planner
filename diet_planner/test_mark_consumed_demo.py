#!/usr/bin/env python3
"""
Test script to mark meals as consumed for demo purposes
This will create consumption data to test the weekly dashboard
"""

import sqlite3
import requests
import json
from datetime import datetime, timedelta

# Backend URL
BASE_URL = 'http://127.0.0.1:5000'

def test_mark_consumed_demo():
    """Mark various meals as consumed for demo purposes"""
    
    # Test user ID (assuming user exists)
    user_id = 1
    
    # Get current date and calculate dates for the week
    today = datetime.now()
    
    # Test data - mark meals for different days
    test_consumption_data = [
        # Sunday - 2 meals (complete day)
        {
            'date': (today - timedelta(days=today.weekday() + 1)).strftime('%Y-%m-%d'),
            'meal_type': 'morning',
            'foods': [
                {'food': 'Oats', 'calories': 150, 'protein': 5, 'carbs': 30, 'fat': 3},
                {'food': 'Banana', 'calories': 105, 'protein': 1, 'carbs': 27, 'fat': 0}
            ]
        },
        {
            'date': (today - timedelta(days=today.weekday() + 1)).strftime('%Y-%m-%d'),
            'meal_type': 'afternoon',
            'foods': [
                {'food': 'Rice', 'calories': 200, 'protein': 4, 'carbs': 45, 'fat': 1},
                {'food': 'Dal', 'calories': 120, 'protein': 8, 'carbs': 20, 'fat': 1}
            ]
        },
        
        # Monday - 1 meal (incomplete day)
        {
            'date': (today - timedelta(days=today.weekday())).strftime('%Y-%m-%d'),
            'meal_type': 'morning',
            'foods': [
                {'food': 'Upma', 'calories': 180, 'protein': 4, 'carbs': 35, 'fat': 2}
            ]
        },
        
        # Tuesday - 3 meals (complete day)
        {
            'date': (today - timedelta(days=today.weekday() - 1)).strftime('%Y-%m-%d'),
            'meal_type': 'morning',
            'foods': [
                {'food': 'Poha', 'calories': 160, 'protein': 3, 'carbs': 32, 'fat': 2}
            ]
        },
        {
            'date': (today - timedelta(days=today.weekday() - 1)).strftime('%Y-%m-%d'),
            'meal_type': 'afternoon',
            'foods': [
                {'food': 'Chapati', 'calories': 140, 'protein': 4, 'carbs': 28, 'fat': 2},
                {'food': 'Vegetables', 'calories': 80, 'protein': 2, 'carbs': 15, 'fat': 1}
            ]
        },
        {
            'date': (today - timedelta(days=today.weekday() - 1)).strftime('%Y-%m-%d'),
            'meal_type': 'dinner',
            'foods': [
                {'food': 'Quinoa', 'calories': 170, 'protein': 6, 'carbs': 30, 'fat': 3}
            ]
        }
    ]
    
    print("🍽️ Creating demo consumption data...")
    print(f"📅 Testing with user_id: {user_id}")
    
    success_count = 0
    total_count = len(test_consumption_data)
    
    for consumption in test_consumption_data:
        try:
            response = requests.post(f'{BASE_URL}/mark_consumed_for_date', json={
                'user_id': user_id,
                'meal_type': consumption['meal_type'],
                'date': consumption['date'],
                'foods': consumption['foods']
            })
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ {consumption['date']} {consumption['meal_type']}: {result['message']}")
                success_count += 1
            else:
                print(f"❌ Failed to mark {consumption['date']} {consumption['meal_type']}: {response.text}")
                
        except Exception as e:
            print(f"❌ Error marking {consumption['date']} {consumption['meal_type']}: {e}")
    
    print(f"\n📊 Demo data creation complete: {success_count}/{total_count} successful")
    
    # Test the dashboard endpoints
    print("\n🔍 Testing dashboard endpoints...")
    
    try:
        # Test consumption status
        response = requests.get(f'{BASE_URL}/get_consumption_status/{user_id}')
        if response.status_code == 200:
            consumption_status = response.json()
            print(f"✅ Consumption status loaded: {len(consumption_status.get('consumption_status', {}))} days with data")
        else:
            print(f"❌ Failed to load consumption status: {response.text}")
            
        # Test day completion
        response = requests.get(f'{BASE_URL}/get_day_completion_status/{user_id}')
        if response.status_code == 200:
            day_completion = response.json()
            completed_days = sum(1 for day_data in day_completion.get('day_completion', {}).values() 
                               if day_data.get('is_complete', False))
            print(f"✅ Day completion loaded: {completed_days} completed days")
        else:
            print(f"❌ Failed to load day completion: {response.text}")
            
        # Test weekly dashboard
        response = requests.get(f'{BASE_URL}/get_weekly_dashboard/{user_id}')
        if response.status_code == 200:
            weekly_dashboard = response.json()
            dashboard_data = weekly_dashboard.get('weekly_dashboard', {})
            print(f"✅ Weekly dashboard loaded:")
            print(f"   📈 Goal percentage: {dashboard_data.get('goal_percentage', 0)}%")
            print(f"   🔥 Total calories: {dashboard_data.get('total_calories_consumed', 0)}")
            print(f"   🍽️ Meals consumed: {dashboard_data.get('total_meals_consumed', 0)}/{dashboard_data.get('total_possible_meals', 21)}")
        else:
            print(f"❌ Failed to load weekly dashboard: {response.text}")
            
    except Exception as e:
        print(f"❌ Error testing dashboard endpoints: {e}")
    
    print("\n🎯 Demo setup complete! You can now test the mark consumed functionality and weekly dashboard.")
    print("💡 Navigate to the weekly plan and try marking meals as consumed.")

if __name__ == "__main__":
    test_mark_consumed_demo()