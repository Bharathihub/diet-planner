#!/usr/bin/env python3
"""
Check what dates are in the user's meal plan
"""

import requests
import json

BASE_URL = "http://127.0.0.1:5000"
user_id = 50

response = requests.get(f"{BASE_URL}/get_current_meal_plan/{user_id}")
if response.status_code == 200:
    data = response.json()
    if data.get('has_plan'):
        meal_plan = data.get('meal_plan', {})
        print("📅 Dates in meal plan:")
        for date in sorted(meal_plan.keys()):
            meals = meal_plan[date]
            print(f"   {date}: {list(meals.keys())}")
        
        print(f"\n📆 Week range: {data.get('week_start')} to {data.get('week_end')}")
    else:
        print("No meal plan found")
else:
    print(f"Error: {response.status_code}")