#!/usr/bin/env python3
"""
Generate a new meal plan for the current week
"""

import requests
import json
from datetime import datetime, timedelta

BASE_URL = "http://127.0.0.1:5000"
user_id = 50

def generate_new_meal_plan():
    print("🍽️ Generating new meal plan for current week...")
    
    # Step 1: Generate diet plan
    print("1. Generating AI diet plan...")
    response = requests.post(f"{BASE_URL}/ai_dietplan/{user_id}", 
                           json={"budget": 300},
                           headers={'Content-Type': 'application/json'})
    
    if response.status_code == 200:
        diet_plan = response.json()
        print(f"   ✅ Generated plan with {len(diet_plan.get('recommended_foods', []))} foods")
        
        # Step 2: Create weekly meal plan
        print("2. Creating weekly meal plan...")
        
        # Get current week dates (Sunday to Saturday)
        today = datetime.now()
        days_since_sunday = today.weekday() + 1 if today.weekday() != 6 else 0
        week_start = today - timedelta(days=days_since_sunday)
        
        weekly_plan = {}
        recommended_foods = diet_plan.get('recommended_foods', [])
        
        # Group foods by meal type
        foods_by_meal = {
            'morning': [f for f in recommended_foods if f['meal'] == 'morning'],
            'afternoon': [f for f in recommended_foods if f['meal'] == 'afternoon'], 
            'dinner': [f for f in recommended_foods if f['meal'] == 'dinner']
        }
        
        # Create plan for each day of the week
        for i in range(7):
            date = (week_start + timedelta(days=i)).strftime("%Y-%m-%d")
            weekly_plan[date] = {
                'breakfast': foods_by_meal['morning'][:3] if foods_by_meal['morning'] else [],
                'lunch': foods_by_meal['afternoon'][:3] if foods_by_meal['afternoon'] else [],
                'dinner': foods_by_meal['dinner'][:3] if foods_by_meal['dinner'] else []
            }
        
        # Step 3: Save the meal plan
        print("3. Saving meal plan...")
        save_response = requests.post(f"{BASE_URL}/save_meal_plan", json={
            "user_id": user_id,
            "meal_plan": weekly_plan,
            "selected_foods": {}  # Empty for now
        }, headers={'Content-Type': 'application/json'})
        
        if save_response.status_code == 200:
            print("   ✅ Meal plan saved successfully!")
            
            # Show today's plan
            today_str = today.strftime("%Y-%m-%d")
            if today_str in weekly_plan:
                today_plan = weekly_plan[today_str]
                print(f"\n📅 Today's plan ({today_str}):")
                for meal, foods in today_plan.items():
                    print(f"   {meal}: {[f['food'] for f in foods]}")
            
            return True
        else:
            print(f"   ❌ Failed to save meal plan: {save_response.status_code}")
            return False
    else:
        print(f"   ❌ Failed to generate diet plan: {response.status_code}")
        return False

if __name__ == "__main__":
    generate_new_meal_plan()