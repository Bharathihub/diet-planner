import requests
import json

# Test with existing non-veg user
try:
    login_response = requests.post('http://127.0.0.1:5000/login', json={'name': 'nonvegtest', 'password': 'test123'})
    if login_response.status_code == 200:
        user_id = login_response.json()['user_id']
        print(f'Testing with User ID: {user_id}')
        
        # Get available foods
        foods_response = requests.get(f'http://127.0.0.1:5000/available_foods/{user_id}')
        if foods_response.status_code == 200:
            foods_data = foods_response.json()
            
            # Check specifically for dinner non-veg foods
            dinner_foods = foods_data.get('foods_by_meal', {}).get('dinner', [])
            dinner_nonveg = [f for f in dinner_foods if f.get('veg_type') == 'non-veg']
            
            print(f'Dinner non-veg foods ({len(dinner_nonveg)} total):')
            for food in dinner_nonveg:
                print(f'  - {food["food"]} ({food["veg_type"]})')
            
            # Check if our updated items are there
            updated_items = ['Egg Curry', 'Clear Chicken Soup']
            found_items = [f["food"] for f in dinner_nonveg if f["food"] in updated_items]
            
            print(f'\nUpdated items found: {found_items}')
            if len(found_items) == 2:
                print('✅ SUCCESS: Both Egg Curry and Clear Chicken Soup are now non-veg!')
            else:
                print('❌ ERROR: Some updated items are missing')
        else:
            print(f'Error getting foods: {foods_response.json()}')
    else:
        print(f'Login failed: {login_response.json()}')
except Exception as e:
    print(f'Error: {e}')