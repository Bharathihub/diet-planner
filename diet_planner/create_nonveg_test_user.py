import requests
import json

# Test creating a non-vegetarian user
BASE_URL = "http://localhost:5000"

def create_nonveg_user():
    """Create a test non-vegetarian user"""
    
    user_data = {
        "name": "NonVegTestUser",
        "age": 28,
        "weight": 70.0,
        "height": 175.0,
        "health_conditions": "normal",
        "diet_preference": "non-veg",
        "password": "test123"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/register", json=user_data)
        
        if response.status_code == 200:
            print("✅ Non-vegetarian user created successfully!")
            print(f"Response: {response.json()}")
            
            # Test login
            login_data = {
                "name": "NonVegTestUser",
                "password": "test123"
            }
            
            login_response = requests.post(f"{BASE_URL}/login", json=login_data)
            if login_response.status_code == 200:
                user_id = login_response.json()["user_id"]
                print(f"✅ Login successful! User ID: {user_id}")
                
                # Test getting available foods
                foods_response = requests.get(f"{BASE_URL}/available_foods/{user_id}")
                if foods_response.status_code == 200:
                    foods_data = foods_response.json()
                    print(f"✅ Available foods loaded!")
                    
                    # Count veg vs non-veg foods
                    total_foods = 0
                    veg_foods = 0
                    nonveg_foods = 0
                    
                    for meal_type, foods in foods_data["foods_by_meal"].items():
                        for food in foods:
                            total_foods += 1
                            if food.get("veg_type") == "veg":
                                veg_foods += 1
                            elif food.get("veg_type") == "non-veg":
                                nonveg_foods += 1
                    
                    print(f"📊 Food Statistics:")
                    print(f"   Total foods: {total_foods}")
                    print(f"   🥬 Vegetarian: {veg_foods}")
                    print(f"   🍗 Non-vegetarian: {nonveg_foods}")
                    
                    # Show some sample foods
                    print(f"\n🍽️ Sample breakfast foods:")
                    breakfast_foods = foods_data["foods_by_meal"].get("morning", [])[:5]
                    for food in breakfast_foods:
                        veg_icon = "🥬" if food.get("veg_type") == "veg" else "🍗"
                        print(f"   {veg_icon} {food['food']}")
                        
                else:
                    print(f"❌ Failed to get foods: {foods_response.status_code}")
                    print(foods_response.text)
            else:
                print(f"❌ Login failed: {login_response.status_code}")
                print(login_response.text)
        else:
            print(f"❌ Registration failed: {response.status_code}")
            print(response.text)
            
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to server. Make sure Flask app is running on localhost:5000")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    create_nonveg_user()