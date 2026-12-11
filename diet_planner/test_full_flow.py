import requests
import json

def test_complete_flow():
    """Test the complete flow: login -> get available foods -> generate diet plan"""
    
    print("=== Testing Complete Flow ===")
    
    # 1. Login
    login_response = requests.post('http://127.0.0.1:5000/login', json={
        "name": "john",
        "password": "password123"
    })
    
    if login_response.status_code != 200:
        print("❌ Login failed")
        return
    
    user_id = login_response.json()['user_id']
    print(f"✅ Login successful, user ID: {user_id}")
    
    # 2. Get available foods
    foods_response = requests.get(f'http://127.0.0.1:5000/available_foods/{user_id}')
    
    if foods_response.status_code != 200:
        print("❌ Failed to get available foods")
        return
    
    foods_data = foods_response.json()
    print(f"✅ Got available foods: {foods_data['total_foods']} total")
    
    # Show breakdown by meal
    for meal_type, foods in foods_data['foods_by_meal'].items():
        print(f"  {meal_type}: {len(foods)} foods available")
    
    # 3. Test diet plan generation (original endpoint)
    diet_response = requests.post(f'http://127.0.0.1:5000/ai_dietplan/{user_id}', json={"budget": 300})
    
    if diet_response.status_code == 200:
        diet_data = diet_response.json()
        print(f"✅ Diet plan generated: {len(diet_data['recommended_foods'])} foods selected")
        print(f"  Total cost: ₹{diet_data['total_cost']}")
    else:
        print("❌ Diet plan generation failed")

if __name__ == "__main__":
    test_complete_flow()