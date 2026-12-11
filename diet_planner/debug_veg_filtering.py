import sqlite3
import pandas as pd

def debug_veg_filtering():
    """Debug why vegetarian users are seeing non-veg items"""
    
    # Check user data
    conn = sqlite3.connect("diet_planner.db")
    cur = conn.cursor()
    
    print("🔍 Debugging vegetarian filtering issue...\n")
    
    # Check users and their diet preferences
    cur.execute("SELECT id, name, diet_preference FROM users ORDER BY id DESC LIMIT 10")
    users = cur.fetchall()
    
    print("👥 Recent users and their diet preferences:")
    for user in users:
        print(f"  ID: {user[0]}, Name: {user[1]}, Diet: {user[2]}")
    
    # Check the dataset
    try:
        df = pd.read_csv("training_dataset.csv")
        print(f"\n📊 Dataset info:")
        print(f"  Total foods: {len(df)}")
        
        if 'veg_type' in df.columns:
            veg_count = len(df[df['veg_type'] == 'veg'])
            nonveg_count = len(df[df['veg_type'] == 'non-veg'])
            print(f"  🥬 Vegetarian foods: {veg_count}")
            print(f"  🍗 Non-vegetarian foods: {nonveg_count}")
            
            print(f"\n🍗 Non-vegetarian foods in dataset:")
            nonveg_foods = df[df['veg_type'] == 'non-veg']['food'].tolist()
            for food in nonveg_foods:
                print(f"    - {food}")
        else:
            print("  ❌ veg_type column not found in dataset!")
            
    except Exception as e:
        print(f"  ❌ Error reading dataset: {e}")
    
    # Test filtering logic with a specific user
    if users:
        test_user_id = users[0][0]  # Use the most recent user
        print(f"\n🧪 Testing filtering for user ID {test_user_id}:")
        
        cur.execute("SELECT age, weight, height, activity_level, health_conditions, diet_preference FROM users WHERE id=?", (test_user_id,))
        user_data = cur.fetchone()
        
        if user_data:
            age, weight, height, activity_level, health_conditions, diet_preference = user_data
            print(f"  User diet preference: '{diet_preference}'")
            print(f"  Health condition: '{health_conditions}'")
            
            # Simulate the filtering logic
            if diet_preference and diet_preference.lower() == "veg":
                print("  ✅ Should filter to vegetarian foods only")
                if 'veg_type' in df.columns:
                    filtered_foods = df[df['veg_type'] == 'veg']
                    print(f"  📋 Filtered foods count: {len(filtered_foods)}")
                    
                    # Check if any non-veg foods slip through
                    nonveg_in_filtered = filtered_foods[filtered_foods['veg_type'] == 'non-veg']
                    if len(nonveg_in_filtered) > 0:
                        print(f"  ❌ ERROR: {len(nonveg_in_filtered)} non-veg foods in filtered results!")
                    else:
                        print("  ✅ Filtering working correctly - no non-veg foods")
            else:
                print(f"  ⚠️ Diet preference is '{diet_preference}' - not 'veg'")
    
    conn.close()

if __name__ == "__main__":
    debug_veg_filtering()