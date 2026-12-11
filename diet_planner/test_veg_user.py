import requests
import json

# Create a vegetarian test user
user_data = {
    'name': 'vegtest',
    'age': 25,
    'weight': 65,
    'height': 165,
    'health_conditions': 'normal',
    'diet_preference': 'veg',
    'password': 'test123',
    'email': 'vegtest@example.com',
    'phone': '1234567890'
}

try:
    response = requests.post('http://127.0.0.1:5000/register', json=user_data)
    print(f'Registration: {response.status_code}')
    if response.status_code == 200:
        print('User created successfully')
        
        # Now test available foods
        login_response = requests.post('http://127.0.0.1:5000/login', json={'name': 'vegtest', 'password': 'test123'})
        if login_response.status_code == 200:
            user_id = login_response.json()['user_id']
            print(f'User ID: {user_id}')
            
            # Get available foods
            foods_response = requests.get(f'http://127.0.0.1:5000/available_foods/{user_id}')
            print(f'Foods response: {foods_response.status_code}')
            if foods_response.status_code == 200:
                foods_data = foods_response.json()
                print(f'Total foods returned: {foods_data.get("total_foods", 0)}')
                
                # Check for non-veg foods in each meal
                for meal_type, foods in foods_data.get('foods_by_meal', {}).items():
                    nonveg_foods = [f for f in foods if f.get('veg_type') == 'non-veg']
                    if nonveg_foods:
                        print(f'ERROR: Found {len(nonveg_foods)} non-veg foods in {meal_type}:')
                        for food in nonveg_foods:
                            print(f'  - {food["food"]} ({food["veg_type"]})')
                    else:
                        print(f'SUCCESS: {meal_type} has only vegetarian foods ({len(foods)} total)')
            else:
                print(f'Error: {foods_response.json()}')
        else:
            print(f'Login failed: {login_response.json()}')
    else:
        print(f'Registration failed: {response.json()}')
except Exception as e:
    print(f'Error: {e}')