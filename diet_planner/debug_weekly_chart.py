#!/usr/bin/env python3

import requests
import json

def debug_weekly_chart_data():
    """Debug the weekly chart data to see why bars look consistent"""
    
    # Test with user 50 who has been marking meals
    user_id = 50
    
    try:
        response = requests.get(f'http://localhost:5000/health_dashboard/{user_id}')
        
        if response.status_code == 200:
            data = response.json()
            
            print("=== WEEKLY CHART DATA DEBUG ===")
            print(f"User ID: {user_id}")
            print(f"Weekly meal completion: {data['weekly']['meal_completion_percentage']:.1f}%")
            print(f"Total meals consumed: {data['weekly']['meals_consumed']}/{data['weekly']['total_possible_meals']}")
            
            print("\n=== DAILY BREAKDOWN ===")
            for day_data in data['weekly']['chart_data']:
                print(f"{day_data['day']}: {day_data['meals_consumed']}/3 meals = {day_data['completion_percentage']:.1f}% (Calories: {day_data['calories']})")
            
            print("\n=== FRONTEND CHART HEIGHTS ===")
            for day_data in data['weekly']['chart_data']:
                height_percent = min(day_data['completion_percentage'], 100)
                bar_color = '#10b981' if day_data['meals_consumed'] == 3 else '#3b82f6'
                print(f"{day_data['day']}: height={height_percent}% color={bar_color}")
                
        else:
            print(f"Error: {response.status_code} - {response.text}")
            
    except Exception as e:
        print(f"Request failed: {e}")

if __name__ == "__main__":
    debug_weekly_chart_data()