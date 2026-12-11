import requests
import json

def debug_user_foods(user_id):
    """Debug food availability for a specific user"""
    
    print(f"=== Debugging User ID: {user_id} ===")
    
    try:
        # Get available foods
        response = requests.get(f'http://127.0.0.1:5000/available_foods/{user_id}')
        
        if response.status_code == 200:
            data = response.json()
            print(f"User ID: {data['user_id']}")
            print(f"Age: {data['age']}")
            print(f"BMI: {data['bmi']}")
            print(f"Condition: {data['condition']}")
            print(f"Total foods: {data['total_foods']}")
            
            foods_by_meal = data['foods_by_meal']
            
            for meal_type, foods in foods_by_meal.items():
                print(f"\n{meal_type.upper()}:")
                print(f"  Count: {len(foods)}")
                
                if len(foods) == 0:
                    print("  ❌ NO FOODS!")
                else:
                    print("  ✅ Foods available:")
                    for i, food in enumerate(foods[:3]):
                        print(f"    {i+1}. {food['food']} - {food['calories']} kcal")
                    if len(foods) > 3:
                        print(f"    ... and {len(foods) - 3} more")
        else:
            print(f"❌ API Error: {response.status_code}")
            print(f"Response: {response.text}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

def check_user_profile(user_id):
    """Check what's in the user profile"""
    import sqlite3
    
    conn = sqlite3.connect("diet_planner.db")
    cur = conn.cursor()
    cur.execute("SELECT id, name, age, weight, height, health_conditions FROM users WHERE id=?", (user_id,))
    user = cur.fetchone()
    conn.close()
    
    if user:
        print(f"\nUser Profile (ID {user_id}):")
        print(f"  Name: {user[1]}")
        print(f"  Age: {user[2]}")
        print(f"  Weight: {user[3]}")
        print(f"  Height: {user[4]}")
        print(f"  Health Conditions: {user[5]}")
    else:
        print(f"❌ User ID {user_id} not found in database")

if __name__ == "__main__":
    # Test the recent user IDs from the logs
    for user_id in [4, 7]:
        check_user_profile(user_id)
        debug_user_foods(user_id)
        print("\n" + "="*50 + "\n")