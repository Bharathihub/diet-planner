#!/usr/bin/env python3

import requests
import json

def test_foods_by_condition():
    base_url = "http://127.0.0.1:5000"
    
    # Test different conditions
    conditions = [
        ("normal", "Normal"),
        ("diabetes", "Diabetes"), 
        ("hypertension", "Hypertension"),
        ("heart", "Heart"),
        ("obesity", "Obesity")
    ]
    
    user_ids = {}
    
    # Register users for each condition
    for condition, suffix in conditions:
        register_data = {
            "name": f"Test{suffix}",
            "age": 35,
            "weight": 70,
            "height": 165,
            "health_conditions": condition,
            "password": "test123"
        }
        
        try:
            response = requests.post(f"{base_url}/register", json=register_data)
            if response.status_code == 200:
                # Login to get user ID
                login_data = {"name": f"Test{suffix}", "password": "test123"}
                login_response = requests.post(f"{base_url}/login", json=login_data)
                if login_response.status_code == 200:
                    user_ids[condition] = login_response.json()["user_id"]
        except Exception as e:
            print(f"Error with {condition}: {e}")
    
    print("=== FOOD COMPARISON BY CONDITION ===\n")
    
    # Get foods for each condition and compare
    condition_foods = {}
    
    for condition in ["normal", "diabetes", "hypertension", "heart", "obesity"]:
        if condition in user_ids:
            try:
                response = requests.get(f"{base_url}/available_foods/{user_ids[condition]}")
                if response.status_code == 200:
                    data = response.json()
                    condition_foods[condition] = {
                        'morning': [food['food'] for food in data['foods_by_meal'].get('morning', [])],
                        'afternoon': [food['food'] for food in data['foods_by_meal'].get('afternoon', [])],
                        'dinner': [food['food'] for food in data['foods_by_meal'].get('dinner', [])]
                    }
                    print(f"{condition.upper()} - Total: {data['total_foods']} foods")
                    for meal_type, foods in condition_foods[condition].items():
                        print(f"  {meal_type}: {len(foods)} foods")
                        print(f"    Sample: {', '.join(foods[:5])}")
                    print()
            except Exception as e:
                print(f"Error getting foods for {condition}: {e}")
    
    # Check for overlaps
    print("=== FOOD OVERLAP ANALYSIS ===\n")
    
    if len(condition_foods) >= 2:
        conditions_list = list(condition_foods.keys())
        
        for i in range(len(conditions_list)):
            for j in range(i + 1, len(conditions_list)):
                cond1, cond2 = conditions_list[i], conditions_list[j]
                
                print(f"Comparing {cond1.upper()} vs {cond2.upper()}:")
                
                for meal_type in ['morning', 'afternoon', 'dinner']:
                    foods1 = set(condition_foods[cond1][meal_type])
                    foods2 = set(condition_foods[cond2][meal_type])
                    
                    common = foods1.intersection(foods2)
                    unique1 = foods1 - foods2
                    unique2 = foods2 - foods1
                    
                    overlap_percent = (len(common) / len(foods1.union(foods2))) * 100 if foods1.union(foods2) else 0
                    
                    print(f"  {meal_type}: {overlap_percent:.1f}% overlap ({len(common)} common foods)")
                    if len(common) > 0:
                        print(f"    Common: {', '.join(list(common)[:5])}")
                    if len(unique1) > 0:
                        print(f"    Only in {cond1}: {', '.join(list(unique1)[:3])}")
                    if len(unique2) > 0:
                        print(f"    Only in {cond2}: {', '.join(list(unique2)[:3])}")
                print()

if __name__ == "__main__":
    test_foods_by_condition()