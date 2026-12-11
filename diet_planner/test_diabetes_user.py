import requests
import json

def test_diabetes_user():
    """Test that diabetes user has good food options for all meals"""
    
    # Login as diabetic user
    login_response = requests.post('http://127.0.0.1:5000/login', json={
        "name": "diabetic_user",
        "password": "test123"
    })
    
    if login_response.status_code != 200:
        print("❌ Login failed")
        return
    
    user_id = login_response.json()['user_id']
    print(f"✅ Logged in as diabetic user, ID: {user_id}")
    
    # Get available foods
    foods_response = requests.get(f'http://127.0.0.1:5000/available_foods/{user_id}')
    
    if foods_response.status_code != 200:
        print("❌ Failed to get available foods")
        return
    
    data = foods_response.json()
    print(f"✅ User condition: {data['condition']}")
    print(f"Total foods available: {data['total_foods']}")
    
    foods_by_meal = data['foods_by_meal']
    
    # Check each meal type
    for meal_type, foods in foods_by_meal.items():
        print(f"\n=== {meal_type.upper()} ===")
        print(f"Available foods: {len(foods)}")
        
        if len(foods) == 0:
            print("❌ NO FOODS AVAILABLE!")
        elif len(foods) < 5:
            print("⚠️  Limited options (less than 5)")
        else:
            print("✅ Good variety available")
        
        # Show first 5 foods with nutrition info
        for i, food in enumerate(foods[:5]):
            print(f"  {i+1}. {food['food']}")
            print(f"     {food['calories']} kcal | {food['protein']}g protein | {food['fat']}g fat | {food['carbs']}g carbs")

if __name__ == "__main__":
    test_diabetes_user()