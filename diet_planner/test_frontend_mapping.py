import requests

def simulate_frontend_logic():
    """Simulate exactly what the frontend does"""
    
    # Get API response
    response = requests.get('http://127.0.0.1:5000/available_foods/4')
    data = response.json()
    
    print(f"User: {data['user_id']}, Condition: {data['condition']}")
    
    # Frontend meal type definitions (after fix)
    mealTypes = [
        {'key': 'breakfast', 'label': 'Breakfast', 'meals': ['morning', 'breakfast']},
        {'key': 'lunch', 'label': 'Lunch', 'meals': ['afternoon', 'lunch']},
        {'key': 'dinner', 'label': 'Dinner', 'meals': ['dinner', 'evening']}
    ]
    
    foods_by_meal = data['foods_by_meal']
    
    print("\n=== Simulating Frontend Logic ===")
    
    for mealType in mealTypes:
        # This is exactly what the frontend does
        if foods_by_meal:
            allFoods = foods_by_meal.get(mealType['meals'][0], [])
        else:
            allFoods = []
        
        print(f"\n{mealType['label']}:")
        print(f"  Looking for key: '{mealType['meals'][0]}'")
        print(f"  Found foods: {len(allFoods)}")
        
        if len(allFoods) == 0:
            print("  ❌ NO FOODS - This is what user sees!")
        else:
            print(f"  ✅ {len(allFoods)} foods available")
            # Show first 3
            for i, food in enumerate(allFoods[:3]):
                print(f"    {i+1}. {food['food']}")

if __name__ == "__main__":
    simulate_frontend_logic()