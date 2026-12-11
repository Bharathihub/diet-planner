import requests

def check_api_response_keys():
    """Check what keys the API returns for foods_by_meal"""
    
    # Test with user ID 4 (diabetes user)
    response = requests.get('http://127.0.0.1:5000/available_foods/4')
    
    if response.status_code == 200:
        data = response.json()
        foods_by_meal = data['foods_by_meal']
        
        print("=== API Response Keys ===")
        print("foods_by_meal keys:")
        for key in foods_by_meal.keys():
            count = len(foods_by_meal[key])
            print(f"  '{key}': {count} foods")
        
        print("\n=== Frontend Mapping ===")
        frontend_mapping = [
            {'key': 'breakfast', 'meals': ['morning', 'breakfast']},
            {'key': 'lunch', 'meals': ['afternoon', 'lunch']}, 
            {'key': 'dinner', 'meals': ['dinner', 'evening']}
        ]
        
        for mapping in frontend_mapping:
            frontend_key = mapping['key']
            api_key = mapping['meals'][0]  # This is what mealType.meals[0] would be
            
            if api_key in foods_by_meal:
                count = len(foods_by_meal[api_key])
                print(f"  {frontend_key} -> '{api_key}': ✅ {count} foods")
            else:
                print(f"  {frontend_key} -> '{api_key}': ❌ KEY NOT FOUND")
                
    else:
        print(f"❌ API Error: {response.status_code}")

if __name__ == "__main__":
    check_api_response_keys()