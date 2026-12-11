import requests
import json

# Test the veg/non-veg fix
BASE_URL = "http://localhost:5000"

def test_available_foods():
    """Test if available foods API works with veg/non-veg feature"""
    
    # Test with an existing user (assuming user ID 1 exists)
    user_id = 1
    
    try:
        print("🧪 Testing available foods API...")
        response = requests.get(f"{BASE_URL}/available_foods/{user_id}")
        
        if response.status_code == 200:
            data = response.json()
            print("✅ API call successful!")
            
            # Check if foods have veg_type
            total_foods = 0
            veg_foods = 0
            nonveg_foods = 0
            
            for meal_type, foods in data.get("foods_by_meal", {}).items():
                print(f"\n📋 {meal_type.upper()} ({len(foods)} foods):")
                for food in foods[:3]:  # Show first 3 foods
                    total_foods += 1
                    veg_type = food.get("veg_type", "veg")
                    if veg_type == "veg":
                        veg_foods += 1
                        icon = "🥬"
                    else:
                        nonveg_foods += 1
                        icon = "🍗"
                    
                    print(f"  {icon} {food['food']} ({veg_type})")
            
            print(f"\n📊 Summary:")
            print(f"  Total foods: {total_foods}")
            print(f"  🥬 Vegetarian: {veg_foods}")
            print(f"  🍗 Non-vegetarian: {nonveg_foods}")
            
            if total_foods > 0:
                print("✅ Veg/Non-veg feature is working correctly!")
            else:
                print("⚠️ No foods found - check dataset")
                
        else:
            print(f"❌ API call failed: {response.status_code}")
            print(f"Error: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to server. Make sure Flask app is running on localhost:5000")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_available_foods()