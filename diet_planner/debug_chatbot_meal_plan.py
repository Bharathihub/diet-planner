#!/usr/bin/env python3

import sqlite3
import json
from datetime import datetime

def debug_meal_plan_retrieval():
    """Debug the meal plan retrieval for chatbot"""
    
    # Connect to database
    conn = sqlite3.connect('diet_planner.db')
    cur = conn.cursor()
    
    # Get all users
    cur.execute("SELECT id, name, health_conditions FROM users")
    users = cur.fetchall()
    
    print("=== USERS IN DATABASE ===")
    for user in users:
        print(f"User ID: {user[0]}, Name: {user[1]}, Condition: {user[2]}")
    
    # Get meal plans
    cur.execute("""
        SELECT user_id, plan_data, week_start_date, week_end_date, is_active, created_at
        FROM saved_meal_plans 
        ORDER BY created_at DESC
    """)
    meal_plans = cur.fetchall()
    
    print("\n=== MEAL PLANS IN DATABASE ===")
    for plan in meal_plans:
        user_id, plan_data, week_start, week_end, is_active, created_at = plan
        print(f"\nUser ID: {user_id}")
        print(f"Week: {week_start} to {week_end}")
        print(f"Active: {is_active}")
        print(f"Created: {created_at}")
        
        # Parse the meal plan data
        try:
            meal_plan = json.loads(plan_data)
            print(f"Meal plan keys: {list(meal_plan.keys())}")
            
            # Show structure for first day
            first_key = list(meal_plan.keys())[0] if meal_plan else None
            if first_key:
                print(f"First day ({first_key}) structure:")
                first_day = meal_plan[first_key]
                for meal_type, foods in first_day.items():
                    print(f"  {meal_type}: {len(foods) if isinstance(foods, list) else 'Not a list'} items")
                    if isinstance(foods, list) and foods:
                        print(f"    Sample food: {foods[0]}")
                        
        except Exception as e:
            print(f"Error parsing meal plan: {e}")
    
    # Test the chatbot meal plan retrieval logic
    print("\n=== TESTING CHATBOT LOGIC ===")
    
    # Get the most recent active meal plan
    cur.execute("""
        SELECT user_id, plan_data, week_start_date, week_end_date
        FROM saved_meal_plans 
        WHERE is_active=1
        ORDER BY created_at DESC
        LIMIT 1
    """)
    meal_plan_row = cur.fetchone()
    
    if meal_plan_row:
        user_id, plan_data, week_start, week_end = meal_plan_row
        meal_plan = json.loads(plan_data)
        
        # Current date logic
        today = datetime.now()
        today_str = today.strftime("%Y-%m-%d")
        current_day_name = today.strftime("%A")
        
        print(f"Today's date: {today_str}")
        print(f"Current day name: {current_day_name}")
        print(f"Meal plan keys: {list(meal_plan.keys())}")
        
        # Test meal retrieval logic
        foods = []
        
        # Try today's date first
        if today_str in meal_plan:
            foods = meal_plan[today_str].get('breakfast', [])
            print(f"Found foods for {today_str}: {[f.get('food', 'No food key') for f in foods]}")
        
        # Try current day name
        elif current_day_name in meal_plan:
            foods = meal_plan[current_day_name].get('breakfast', [])
            print(f"Found foods for {current_day_name}: {[f.get('food', 'No food key') for f in foods]}")
        
        # Try all keys
        else:
            print("Trying all keys...")
            for day_key in meal_plan.keys():
                if day_key.lower() in [current_day_name.lower(), today_str]:
                    foods = meal_plan[day_key].get('breakfast', [])
                    print(f"Found foods for {day_key}: {[f.get('food', 'No food key') for f in foods]}")
                    break
            
            if not foods:
                print("No foods found with any key matching logic")
                # Show what's actually in the first day for debugging
                first_key = list(meal_plan.keys())[0]
                first_day_breakfast = meal_plan[first_key].get('breakfast', [])
                print(f"First day ({first_key}) breakfast: {[f.get('food', 'No food key') for f in first_day_breakfast]}")
    
    conn.close()

if __name__ == "__main__":
    debug_meal_plan_retrieval()