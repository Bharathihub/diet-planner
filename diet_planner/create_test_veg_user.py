import requests
import json

# Create a test vegetarian user
BASE_URL = "http://localhost:5000"

def create_test_veg_user():
    """Create a test vegetarian user for debugging"""
    
    user_data = {
        "name": "TestVegUser2024",
        "age": 25,
        "weight": 65.0,
        "height": 170.0,
        "health_conditions": "normal",
        "diet_preference": "veg",
        "password": "test123"
    }
    
    try:
        print("🧪 Creating test vegetarian user...")
        response = requests.post(f"{BASE_URL}/register", json=user_data)
        
        if response.status_code == 200:
            print("✅ Test vegetarian user created successfully!")
            print(f"Response: {response.json()}")
            
            # Test login
            login_data = {
                "name": "TestVegUser2024",
                "password": "test123"
            }
            
            login_response = requests.post(f"{BASE_URL}/login", json=login_data)
            if login_response.status_code == 200:
                user_id = login_response.json()["user_id"]
                print(f"✅ Login successful! User ID: {user_id}")
                
                # Test getting available foods
                print(f"📞 Testing /available_foods/{user_id}")
                foods_response = requests.get(f"{BASE_URL}/available_foods/{user_id}")
                
                if foods_response.status_code == 200:
                    foods_data = foods_response.json()
                    print(f"✅ Available foods API call successful!")
                    
                    # Quick analysis
                    total_foods = 0
                    nonveg_foods = 0
                    
                    for meal_type, foods in foods_data["foods_by_meal"].items():
                        for food in foods:
                            total_foods += 1
                            if food.get("veg_type") == "non-veg":
                                nonveg_foods += 1
                    
                    print(f"📊 Quick Results:")
                    print(f"  Total foods: {total_foods}")
                    print(f"  Non-veg foods: {nonveg_foods}")
                    
                    if nonveg_foods > 0:
                        print(f"❌ ERROR: {nonveg_foods} non-veg foods found for vegetarian user!")
                    else:
                        print("✅ SUCCESS: Only vegetarian foods returned!")
                        
                    return user_id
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
    
    return None

if __name__ == "__main__":
    create_test_veg_user()