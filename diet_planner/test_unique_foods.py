import requests
import json

def test_unique_foods():
    """Test that the available foods API returns unique foods only"""
    
    user_id = 1
    url = f"http://127.0.0.1:5000/available_foods/{user_id}"
    
    try:
        response = requests.get(url)
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Available Foods API successful!")
            print(f"User: {data['user_id']}, Condition: {data['condition']}")
            
            foods_by_meal = data['foods_by_meal']
            
            for meal_type, foods in foods_by_meal.items():
                print(f"\n=== {meal_type.upper()} ===")
                print(f"Total foods: {len(foods)}")
                
                # Check for duplicates
                food_names = [food['food'] for food in foods]
                unique_names = set(food_names)
                
                if len(food_names) == len(unique_names):
                    print("✅ No duplicates found")
                else:
                    print(f"❌ Found {len(food_names) - len(unique_names)} duplicates")
                
                # Show first 10 foods
                print("Foods available:")
                for i, food in enumerate(foods[:10]):
                    print(f"  {i+1}. {food['food']} - {food['calories']} kcal, {food['protein']}g protein, {food['fat']}g fat, {food['carbs']}g carbs")
                
                if len(foods) > 10:
                    print(f"  ... and {len(foods) - 10} more")
                    
        else:
            print(f"❌ API Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_unique_foods()