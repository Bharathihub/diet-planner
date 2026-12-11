import requests
import json

def test_available_foods_api():
    """Test the new available foods API"""
    
    user_id = 1  # testuser
    url = f"http://127.0.0.1:5000/available_foods/{user_id}"
    
    try:
        response = requests.get(url)
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Available Foods API successful!")
            print(f"User ID: {data['user_id']}")
            print(f"Age: {data['age']}")
            print(f"BMI: {data['bmi']}")
            print(f"Condition: {data['condition']}")
            print(f"Total foods available: {data['total_foods']}")
            
            foods_by_meal = data['foods_by_meal']
            
            print(f"\nFoods by meal type:")
            for meal_type, foods in foods_by_meal.items():
                print(f"  {meal_type}: {len(foods)} foods")
                print(f"    Examples: {[f['food'] for f in foods[:5]]}")
                
        else:
            print(f"❌ API Error: {response.status_code}")
            print(f"Response: {response.json()}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

def test_with_diabetic_user():
    """Test with diabetic user"""
    
    user_id = 5  # diabetic_user we created earlier
    url = f"http://127.0.0.1:5000/available_foods/{user_id}"
    
    try:
        response = requests.get(url)
        
        if response.status_code == 200:
            data = response.json()
            print(f"\n=== Diabetic User Available Foods ===")
            print(f"Condition: {data['condition']}")
            print(f"Total foods available: {data['total_foods']}")
            
            foods_by_meal = data['foods_by_meal']
            
            for meal_type, foods in foods_by_meal.items():
                print(f"  {meal_type}: {len(foods)} foods")
                
        else:
            print(f"❌ API Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_available_foods_api()
    test_with_diabetic_user()