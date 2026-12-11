import requests
import pandas as pd

# Test users for each health condition
test_users = [
    {"name": "diabetes_test", "condition": "diabetes", "password": "test123"},
    {"name": "bp_test", "condition": "bp", "password": "test123"},
    {"name": "obesity_test", "condition": "obesity", "password": "test123"},
    {"name": "heart_test", "condition": "heart", "password": "test123"},
    {"name": "normal_test", "condition": "normal", "password": "test123"}
]

def create_and_test_user(user_info):
    # Create user
    user_data = {
        'name': user_info['name'],
        'age': 30,
        'weight': 70,
        'height': 170,
        'health_conditions': user_info['condition'],
        'diet_preference': 'veg',
        'password': user_info['password'],
        'email': f"{user_info['name']}@example.com",
        'phone': '1234567890'
    }
    
    try:
        # Register user
        response = requests.post('http://127.0.0.1:5000/register', json=user_data)
        if response.status_code != 200:
            print(f"Registration failed for {user_info['condition']}: {response.json()}")
            return
        
        # Login
        login_response = requests.post('http://127.0.0.1:5000/login', 
                                     json={'name': user_info['name'], 'password': user_info['password']})
        if login_response.status_code != 200:
            print(f"Login failed for {user_info['condition']}: {login_response.json()}")
            return
        
        user_id = login_response.json()['user_id']
        
        # Get available foods
        foods_response = requests.get(f'http://127.0.0.1:5000/available_foods/{user_id}')
        if foods_response.status_code != 200:
            print(f"Foods request failed for {user_info['condition']}: {foods_response.json()}")
            return
        
        foods_data = foods_response.json()
        
        print(f"\n=== {user_info['condition'].upper()} CONDITION ===")
        print(f"Total foods available: {foods_data.get('total_foods', 0)}")
        
        # Analyze foods by meal
        for meal_type, foods in foods_data.get('foods_by_meal', {}).items():
            print(f"\n{meal_type.upper()} ({len(foods)} foods):")
            
            # Group by nutritional characteristics
            high_carb = [f for f in foods if f.get('carbs', 0) > 25]
            high_fat = [f for f in foods if f.get('fat', 0) > 10]
            high_protein = [f for f in foods if f.get('protein', 0) > 15]
            low_calorie = [f for f in foods if f.get('calories', 0) < 100]
            
            print(f"  High carb (>25g): {len(high_carb)} foods")
            if high_carb and user_info['condition'] == 'diabetes':
                print(f"    ⚠️  DIABETES CONCERN: {[f['food'] for f in high_carb[:3]]}")
            
            print(f"  High fat (>10g): {len(high_fat)} foods")
            if high_fat and user_info['condition'] in ['heart', 'obesity']:
                print(f"    ⚠️  {user_info['condition'].upper()} CONCERN: {[f['food'] for f in high_fat[:3]]}")
            
            print(f"  High protein (>15g): {len(high_protein)} foods")
            print(f"  Low calorie (<100): {len(low_calorie)} foods")
            
            # Show sample foods
            sample_foods = foods[:5]
            for food in sample_foods:
                print(f"    - {food['food']}: {food['calories']}cal, {food['carbs']}g carbs, {food['fat']}g fat")
        
    except Exception as e:
        print(f"Error testing {user_info['condition']}: {e}")

def analyze_dataset_medically():
    """Analyze the dataset for medical appropriateness"""
    print("\n" + "="*60)
    print("MEDICAL ANALYSIS OF FOOD RECOMMENDATIONS")
    print("="*60)
    
    df = pd.read_csv('training_dataset.csv')
    
    conditions = ['diabetes', 'bp', 'obesity', 'heart', 'normal']
    
    for condition in conditions:
        print(f"\n--- {condition.upper()} CONDITION ANALYSIS ---")
        
        # Get foods safe for this condition
        condition_foods = df[df['safe_for'].str.contains(condition, na=False)]
        
        print(f"Total foods for {condition}: {len(condition_foods)}")
        
        # Analyze nutritional appropriateness
        if condition == 'diabetes':
            high_carb = condition_foods[condition_foods['carbs'] > 30]
            print(f"⚠️  High carb foods (>30g): {len(high_carb)}")
            if len(high_carb) > 0:
                print(f"    Concerning items: {high_carb['food'].tolist()[:3]}")
        
        elif condition == 'obesity':
            high_calorie = condition_foods[condition_foods['calories'] > 200]
            print(f"⚠️  High calorie foods (>200): {len(high_calorie)}")
            if len(high_calorie) > 0:
                print(f"    Concerning items: {high_calorie['food'].tolist()[:3]}")
        
        elif condition == 'heart':
            high_fat = condition_foods[condition_foods['fat'] > 15]
            print(f"⚠️  High fat foods (>15g): {len(high_fat)}")
            if len(high_fat) > 0:
                print(f"    Concerning items: {high_fat['food'].tolist()[:3]}")
        
        elif condition == 'bp':
            # For BP, we should check sodium content, but it's not in our dataset
            # So we'll check for processed foods that are typically high in sodium
            processed_foods = condition_foods[condition_foods['food'].str.contains('Sandwich|Curry|Soup', na=False)]
            print(f"⚠️  Potentially high sodium foods: {len(processed_foods)}")
            if len(processed_foods) > 0:
                print(f"    Items to review: {processed_foods['food'].tolist()[:3]}")

if __name__ == "__main__":
    print("Testing health condition food recommendations...")
    
    # First analyze the dataset
    analyze_dataset_medically()
    
    # Then test with actual users
    print("\n" + "="*60)
    print("TESTING WITH ACTUAL USERS")
    print("="*60)
    
    for user in test_users:
        create_and_test_user(user)