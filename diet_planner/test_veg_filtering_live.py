import requests
import json

# Test the vegetarian filtering with a live API call
BASE_URL = "http://localhost:5000"

def test_veg_filtering():
    """Test vegetarian filtering with actual API calls"""
    
    print("🧪 Testing vegetarian filtering with live API calls...\n")
    
    # Test with an existing vegetarian user
    user_id = 57  # User 'hena' who should be vegetarian
    
    try:
        print(f"📞 Calling /available_foods/{user_id}")
        response = requests.get(f"{BASE_URL}/available_foods/{user_id}")
        
        if response.status_code == 200:
            data = response.json()
            print("✅ API call successful!")
            
            # Analyze the foods returned
            total_foods = 0
            veg_foods = 0
            nonveg_foods = 0
            nonveg_food_names = []
            
            for meal_type, foods in data.get("foods_by_meal", {}).items():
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
                        nonveg_food_names.append(food['food'])
                    
                    # Show first 3 foods per meal
                    if len([f for f in foods if f == food]) <= 3:
                        print(f"  {icon} {food['food']} ({veg_type})")
            
            print(f"\n📊 RESULTS:")
            print(f"  Total foods returned: {total_foods}")
            print(f"  🥬 Vegetarian foods: {veg_foods}")
            print(f"  🍗 Non-vegetarian foods: {nonveg_foods}")
            
            if nonveg_foods > 0:
                print(f"\n❌ ERROR: Found {nonveg_foods} non-vegetarian foods for vegetarian user!")
                print("Non-veg foods that shouldn't be there:")
                for food in nonveg_food_names:
                    print(f"  - {food}")
                print("\n🔍 Check the server console for DEBUG messages to see what went wrong.")
            else:
                print("✅ SUCCESS: Only vegetarian foods returned for vegetarian user!")
                
        else:
            print(f"❌ API call failed: {response.status_code}")
            print(f"Error: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to server. Make sure Flask app is running on localhost:5000")
        print("Run: python app.py")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_veg_filtering()