import requests
import json

def test_diet_plan_api():
    """Test the diet plan API to see what foods are returned"""
    
    # Test with user ID 1 (testuser)
    user_id = 1
    url = f"http://127.0.0.1:5000/ai_dietplan/{user_id}"
    
    try:
        response = requests.post(url, json={"budget": 300})
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ API Response successful!")
            print(f"User ID: {data['user_id']}")
            print(f"Age: {data['age']}")
            print(f"BMI: {data['bmi']}")
            print(f"Condition: {data['condition']}")
            print(f"Budget: {data['budget']}")
            print(f"Total Cost: {data['total_cost']}")
            
            # Count foods by meal type
            foods = data['recommended_foods']
            print(f"\nTotal recommended foods: {len(foods)}")
            
            meal_counts = {}
            for food in foods:
                meal = food['meal']
                if meal not in meal_counts:
                    meal_counts[meal] = []
                meal_counts[meal].append(food['food'])
            
            print("\nFoods by meal type:")
            for meal, food_list in meal_counts.items():
                print(f"  {meal}: {len(food_list)} foods")
                print(f"    Examples: {food_list[:5]}")
                
        else:
            print(f"❌ API Error: {response.status_code}")
            print(f"Response: {response.json()}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

def test_with_different_users():
    """Test with different users to see if condition affects results"""
    
    # Create a user with diabetes condition
    user_data = {
        "name": "diabetic_user",
        "age": 45,
        "weight": 80,
        "height": 170,
        "health_conditions": "diabetes",
        "password": "test123"
    }
    
    try:
        # Register the user
        reg_response = requests.post('http://127.0.0.1:5000/register', json=user_data)
        if reg_response.status_code == 200:
            print("✅ Created diabetic user")
            
            # Login to get user ID
            login_response = requests.post('http://127.0.0.1:5000/login', json={
                "name": "diabetic_user",
                "password": "test123"
            })
            
            if login_response.status_code == 200:
                user_id = login_response.json()['user_id']
                print(f"✅ Logged in, user ID: {user_id}")
                
                # Test diet plan
                diet_response = requests.post(f'http://127.0.0.1:5000/ai_dietplan/{user_id}', json={"budget": 300})
                
                if diet_response.status_code == 200:
                    data = diet_response.json()
                    foods = data['recommended_foods']
                    print(f"\n=== Diabetic User Results ===")
                    print(f"Condition: {data['condition']}")
                    print(f"Total foods: {len(foods)}")
                    
                    meal_counts = {}
                    for food in foods:
                        meal = food['meal']
                        meal_counts[meal] = meal_counts.get(meal, 0) + 1
                    
                    print("Foods by meal:")
                    for meal, count in meal_counts.items():
                        print(f"  {meal}: {count}")
                        
    except Exception as e:
        print(f"❌ Error testing diabetic user: {e}")

if __name__ == "__main__":
    print("=== Testing Diet Plan API ===")
    test_diet_plan_api()
    
    print("\n" + "="*50)
    test_with_different_users()