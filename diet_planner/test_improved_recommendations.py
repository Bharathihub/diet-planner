import requests

def test_condition(condition_name, health_condition):
    """Test food recommendations for a specific health condition"""
    
    # Create test user
    user_data = {
        'name': f'test_{condition_name}',
        'age': 30,
        'weight': 70,
        'height': 170,
        'health_conditions': health_condition,
        'diet_preference': 'veg',
        'password': 'test123',
        'email': f'test_{condition_name}@example.com',
        'phone': '1234567890'
    }
    
    try:
        # Register and login
        requests.post('http://127.0.0.1:5000/register', json=user_data)
        login_response = requests.post('http://127.0.0.1:5000/login', 
                                     json={'name': user_data['name'], 'password': 'test123'})
        
        if login_response.status_code != 200:
            print(f"Login failed for {condition_name}")
            return
        
        user_id = login_response.json()['user_id']
        
        # Get foods
        foods_response = requests.get(f'http://127.0.0.1:5000/available_foods/{user_id}')
        if foods_response.status_code != 200:
            print(f"Foods request failed for {condition_name}")
            return
        
        foods_data = foods_response.json()
        
        print(f"\n=== {condition_name.upper()} CONDITION (IMPROVED) ===")
        print(f"Total foods: {foods_data.get('total_foods', 0)}")
        
        # Check for problematic foods
        all_foods = []
        for meal_foods in foods_data.get('foods_by_meal', {}).values():
            all_foods.extend(meal_foods)
        
        if condition_name == 'diabetes':
            high_carb = [f for f in all_foods if f.get('carbs', 0) > 30]
            print(f"❌ High carb foods (>30g): {len(high_carb)}")
            if high_carb:
                print(f"   Still problematic: {[f['food'] for f in high_carb]}")
            else:
                print("✅ No high carb foods found - GOOD!")
        
        elif condition_name == 'heart':
            high_fat = [f for f in all_foods if f.get('fat', 0) > 15]
            print(f"❌ High fat foods (>15g): {len(high_fat)}")
            if high_fat:
                print(f"   Still problematic: {[f['food'] for f in high_fat]}")
            else:
                print("✅ No high fat foods found - GOOD!")
        
        elif condition_name == 'obesity':
            high_cal = [f for f in all_foods if f.get('calories', 0) > 200]
            print(f"❌ High calorie foods (>200): {len(high_cal)}")
            if high_cal:
                print(f"   Still problematic: {[f['food'] for f in high_cal]}")
            else:
                print("✅ No high calorie foods found - GOOD!")
        
        # Show sample healthy foods
        sample_foods = all_foods[:5]
        print("Sample recommended foods:")
        for food in sample_foods:
            print(f"  - {food['food']}: {food['calories']}cal, {food['carbs']}g carbs, {food['fat']}g fat")
            
    except Exception as e:
        print(f"Error testing {condition_name}: {e}")

if __name__ == "__main__":
    print("Testing IMPROVED health condition recommendations...")
    
    # Test critical conditions
    test_condition('diabetes', 'diabetes')
    test_condition('heart', 'heart')  
    test_condition('obesity', 'obesity')
    
    print("\n" + "="*50)
    print("IMPROVEMENT SUMMARY:")
    print("- Removed high-carb foods from diabetes")
    print("- Removed high-fat foods from heart disease") 
    print("- Maintained low-calorie focus for obesity")
    print("="*50)