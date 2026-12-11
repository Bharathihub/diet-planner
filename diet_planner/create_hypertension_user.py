import requests

def create_and_test_hypertension_user():
    """Create a hypertension user and test their food options"""
    
    # Create hypertension user
    user_data = {
        "name": "hypertension_user",
        "age": 50,
        "weight": 75,
        "height": 165,
        "health_conditions": "hypertension",
        "password": "test123"
    }
    
    # Register
    reg_response = requests.post('http://127.0.0.1:5000/register', json=user_data)
    if reg_response.status_code == 200:
        print("✅ Created hypertension user")
    else:
        print("❌ Failed to create user")
        return
    
    # Login
    login_response = requests.post('http://127.0.0.1:5000/login', json={
        "name": "hypertension_user",
        "password": "test123"
    })
    
    if login_response.status_code != 200:
        print("❌ Login failed")
        return
    
    user_id = login_response.json()['user_id']
    print(f"✅ Logged in as hypertension user, ID: {user_id}")
    
    # Get available foods
    foods_response = requests.get(f'http://127.0.0.1:5000/available_foods/{user_id}')
    
    if foods_response.status_code != 200:
        print("❌ Failed to get available foods")
        return
    
    data = foods_response.json()
    print(f"✅ User condition: {data['condition']}")
    print(f"Total foods available: {data['total_foods']}")
    
    foods_by_meal = data['foods_by_meal']
    
    # Check dinner specifically
    dinner_foods = foods_by_meal.get('dinner', [])
    print(f"\n=== DINNER OPTIONS FOR HYPERTENSION ===")
    print(f"Available dinner foods: {len(dinner_foods)}")
    
    if len(dinner_foods) == 0:
        print("❌ NO DINNER FOODS AVAILABLE!")
    elif len(dinner_foods) < 5:
        print("⚠️  Limited dinner options")
    else:
        print("✅ Good dinner variety available")
    
    # Show all dinner foods
    for i, food in enumerate(dinner_foods):
        print(f"  {i+1}. {food['food']}")
        print(f"     {food['calories']} kcal | {food['protein']}g protein | {food['fat']}g fat | {food['carbs']}g carbs")

if __name__ == "__main__":
    create_and_test_hypertension_user()