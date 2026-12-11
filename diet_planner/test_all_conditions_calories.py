import requests

# Medical calorie guidelines for different conditions (Updated per medical standards)
CALORIE_GUIDELINES = {
    'diabetes': {'min': 1500, 'max': 1800, 'description': 'Focus on complex carbs, fiber, lean protein; avoid refined sugars'},
    'bp': {'min': 1500, 'max': 2000, 'description': 'Emphasize DASH diet: fruits, vegetables, low sodium, whole grains'},
    'obesity': {'min': 1200, 'max': 1600, 'description': 'Calorie deficit of 500-750 kcal/day recommended for gradual weight loss'},
    'heart': {'min': 1500, 'max': 2000, 'description': 'Prioritize heart-healthy fats (omega-3), reduce saturated fat, maintain healthy weight'},
    'normal': {'min': 2000, 'max': 2500, 'description': 'Balanced intake with carbs (45-65%), protein (10-35%), fat (<30% of energy)'}
}

def test_condition_calories(condition_name, health_condition):
    """Test calorie adequacy for a specific health condition"""
    
    # Create test user
    user_data = {
        'name': f'calorie_test_{condition_name}',
        'age': 30,
        'weight': 70,
        'height': 170,
        'health_conditions': health_condition,
        'diet_preference': 'veg',
        'password': 'test123',
        'email': f'calorie_test_{condition_name}@example.com',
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
        
        # Calculate total daily calories (assuming 3 meals per day with 3 foods each)
        total_calories = 0
        meal_calories = {}
        
        for meal_type, foods in foods_data.get('foods_by_meal', {}).items():
            if len(foods) >= 3:
                # Sort foods by calories (highest first) and take top 3
                sorted_foods = sorted(foods, key=lambda x: x.get('calories', 0), reverse=True)
                top_3_foods = sorted_foods[:3]
                meal_cal = sum(f.get('calories', 0) for f in top_3_foods)
                meal_calories[meal_type] = meal_cal
                total_calories += meal_cal
        
        # Get guidelines for this condition
        guidelines = CALORIE_GUIDELINES.get(condition_name, {'min': 1500, 'max': 2000})
        
        print(f"\n=== {condition_name.upper()} CONDITION CALORIE ANALYSIS ===")
        print(f"Medical Guidelines: {guidelines['min']}-{guidelines['max']} calories/day")
        print(f"Current System: {total_calories} calories/day")
        
        # Check adequacy
        if total_calories < guidelines['min']:
            deficit = guidelines['min'] - total_calories
            print(f"❌ INSUFFICIENT: {deficit} calories below minimum!")
            print(f"⚠️  HEALTH RISK: {guidelines['description']}")
        elif total_calories > guidelines['max']:
            excess = total_calories - guidelines['max']
            print(f"⚠️  EXCESSIVE: {excess} calories above maximum")
        else:
            print(f"✅ ADEQUATE: Within recommended range")
        
        # Show meal breakdown
        print(f"\nMeal Breakdown:")
        for meal, calories in meal_calories.items():
            print(f"  {meal}: {calories} calories")
        
        # Show sample foods (highest calorie ones)
        print(f"\nSample foods available:")
        all_foods = []
        for meal_foods in foods_data.get('foods_by_meal', {}).values():
            # Sort by calories and take top 2 from each meal
            sorted_meal_foods = sorted(meal_foods, key=lambda x: x.get('calories', 0), reverse=True)
            all_foods.extend(sorted_meal_foods[:2])
        
        # Sort all foods by calories and show top 6
        all_foods_sorted = sorted(all_foods, key=lambda x: x.get('calories', 0), reverse=True)
        for food in all_foods_sorted[:6]:
            print(f"  - {food['food']}: {food['calories']} cal")
            
        return total_calories, guidelines
        
    except Exception as e:
        print(f"Error testing {condition_name}: {e}")
        return 0, {}

def suggest_calorie_improvements():
    """Suggest foods to add for calorie adequacy"""
    print(f"\n{'='*60}")
    print("SUGGESTED CALORIE IMPROVEMENTS")
    print(f"{'='*60}")
    
    print("\nFoods to ADD for better calorie adequacy:")
    print("1. BREAKFAST additions:")
    print("   - Diabetes Oatmeal (200 cal, 25g carbs)")
    print("   - Protein Smoothie (180 cal, 15g protein)")
    print("   - Avocado Toast (220 cal, healthy fats)")
    
    print("\n2. LUNCH additions:")
    print("   - Quinoa Bowl (250 cal, complete protein)")
    print("   - Lentil Soup (180 cal, fiber-rich)")
    print("   - Grilled Chicken Salad (200 cal, lean protein)")
    
    print("\n3. DINNER additions:")
    print("   - Baked Fish (160 cal, omega-3)")
    print("   - Vegetable Stir-fry (140 cal, nutrients)")
    print("   - Sweet Potato (120 cal, complex carbs)")

if __name__ == "__main__":
    print("COMPREHENSIVE CALORIE ADEQUACY TEST")
    print("="*50)
    
    results = {}
    
    # Test all conditions
    conditions = [
        ('diabetes', 'diabetes'),
        ('bp', 'bp'),
        ('obesity', 'obesity'),
        ('heart', 'heart'),
        ('normal', 'normal')
    ]
    
    for condition_name, health_condition in conditions:
        calories, guidelines = test_condition_calories(condition_name, health_condition)
        results[condition_name] = {
            'actual': calories,
            'min_required': guidelines.get('min', 1500),
            'adequate': calories >= guidelines.get('min', 1500)
        }
    
    # Summary
    print(f"\n{'='*60}")
    print("CALORIE ADEQUACY SUMMARY")
    print(f"{'='*60}")
    
    adequate_count = 0
    for condition, data in results.items():
        status = "✅ ADEQUATE" if data['adequate'] else "❌ INSUFFICIENT"
        print(f"{condition.upper()}: {data['actual']} cal (need {data['min_required']}+) - {status}")
        if data['adequate']:
            adequate_count += 1
    
    print(f"\nOverall: {adequate_count}/{len(results)} conditions have adequate calories")
    
    if adequate_count < len(results):
        suggest_calorie_improvements()