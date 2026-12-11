#!/usr/bin/env python3

"""
Quick debug test to check vegetarian filtering
Run this while the Flask app is running to see debug output
"""

import requests
import sys

def quick_test():
    BASE_URL = "http://localhost:5000"
    
    print("🔍 Quick Debug Test for Vegetarian Filtering")
    print("=" * 50)
    
    # Test with user ID 57 (hena - should be vegetarian)
    user_id = 57
    
    try:
        print(f"📞 Testing /available_foods/{user_id}")
        print("👀 Check the Flask server console for DEBUG messages...")
        print()
        
        response = requests.get(f"{BASE_URL}/available_foods/{user_id}")
        
        if response.status_code == 200:
            data = response.json()
            
            # Count foods by type
            veg_count = 0
            nonveg_count = 0
            nonveg_foods = []
            
            for meal_type, foods in data.get("foods_by_meal", {}).items():
                for food in foods:
                    if food.get("veg_type") == "veg":
                        veg_count += 1
                    elif food.get("veg_type") == "non-veg":
                        nonveg_count += 1
                        nonveg_foods.append(f"{food['food']} ({meal_type})")
            
            print(f"📊 Results:")
            print(f"  🥬 Vegetarian foods: {veg_count}")
            print(f"  🍗 Non-vegetarian foods: {nonveg_count}")
            
            if nonveg_count > 0:
                print(f"\n❌ PROBLEM FOUND: {nonveg_count} non-veg foods for vegetarian user!")
                print("Non-veg foods:")
                for food in nonveg_foods:
                    print(f"  - {food}")
                print("\n🔍 Check the Flask console for DEBUG messages to see why filtering failed.")
            else:
                print("\n✅ SUCCESS: Only vegetarian foods returned!")
                
        else:
            print(f"❌ API Error: {response.status_code}")
            print(response.text)
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Flask server!")
        print("Make sure to run: python app.py")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    quick_test()