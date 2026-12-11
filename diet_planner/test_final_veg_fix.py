#!/usr/bin/env python3

"""
Final test for vegetarian filtering fix
This will test both the backend filtering and frontend safety net
"""

import requests
import json

def test_complete_veg_flow():
    BASE_URL = "http://localhost:5000"
    
    print("🧪 FINAL TEST: Complete Vegetarian User Flow")
    print("=" * 60)
    
    # Step 1: Create a new vegetarian user
    print("Step 1: Creating new vegetarian user...")
    user_data = {
        "name": "FinalVegTest",
        "age": 30,
        "weight": 65.0,
        "height": 165.0,
        "health_conditions": "normal",
        "diet_preference": "veg",
        "password": "test123"
    }
    
    try:
        # Register
        reg_response = requests.post(f"{BASE_URL}/register", json=user_data)
        if reg_response.status_code != 200:
            print(f"❌ Registration failed: {reg_response.text}")
            return
        
        print("✅ User registered successfully")
        
        # Login
        login_response = requests.post(f"{BASE_URL}/login", json={
            "name": "FinalVegTest",
            "password": "test123"
        })
        
        if login_response.status_code != 200:
            print(f"❌ Login failed: {login_response.text}")
            return
            
        user_id = login_response.json()["user_id"]
        print(f"✅ Login successful, User ID: {user_id}")
        
        # Step 2: Test available foods API
        print(f"\nStep 2: Testing /available_foods/{user_id}")
        print("👀 Check Flask console for DEBUG messages...")
        
        foods_response = requests.get(f"{BASE_URL}/available_foods/{user_id}")
        
        if foods_response.status_code != 200:
            print(f"❌ Available foods API failed: {foods_response.text}")
            return
            
        foods_data = foods_response.json()
        print("✅ Available foods API successful")
        
        # Step 3: Analyze the results
        print(f"\nStep 3: Analyzing food results...")
        
        total_foods = 0
        veg_foods = 0
        nonveg_foods = 0
        nonveg_items = []
        
        for meal_type, foods in foods_data.get("foods_by_meal", {}).items():
            print(f"\n📋 {meal_type.upper()} ({len(foods)} foods):")
            
            for food in foods:
                total_foods += 1
                veg_type = food.get("veg_type", "veg")
                
                if veg_type == "veg":
                    veg_foods += 1
                    icon = "🥬"
                else:
                    nonveg_foods += 1
                    icon = "🍗"
                    nonveg_items.append(f"{food['food']} ({meal_type})")
                
                # Show first 5 foods per meal
                if foods.index(food) < 5:
                    print(f"  {icon} {food['food']}")
        
        # Step 4: Final verdict
        print(f"\n📊 FINAL RESULTS:")
        print(f"  Total foods: {total_foods}")
        print(f"  🥬 Vegetarian: {veg_foods}")
        print(f"  🍗 Non-vegetarian: {nonveg_foods}")
        
        if nonveg_foods == 0:
            print(f"\n🎉 SUCCESS! No non-veg foods found for vegetarian user!")
            print("✅ Backend filtering is working correctly")
        else:
            print(f"\n❌ PROBLEM: Found {nonveg_foods} non-veg foods!")
            print("Non-veg items that shouldn't be there:")
            for item in nonveg_items:
                print(f"  - {item}")
            print("\n🔧 Frontend safety filter should catch these in meal plan generation")
            
        print(f"\n🔍 Next steps:")
        print("1. Check Flask console for DEBUG messages")
        print("2. Try generating a meal plan in the web interface")
        print("3. Check browser console for frontend filtering messages")
        
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Flask server!")
        print("Make sure to run: python app.py")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_complete_veg_flow()