#!/usr/bin/env python3
"""
Debug script to check if the dataset is being loaded correctly
"""

import pandas as pd

def debug_dataset_loading():
    try:
        # Load the dataset the same way as app.py
        print("Loading training dataset...")
        training_df = pd.read_csv("training_dataset.csv")
        print(f"Total rows in training dataset: {len(training_df)}")
        
        # Extract foods the same way as app.py
        foods_df = training_df[['food', 'veg_type', 'calories', 'protein', 'carbs', 'fat', 'safe_for', 'meal', 'price']].drop_duplicates()
        print(f"Unique foods after deduplication: {len(foods_df)}")
        
        # Check for new high-calorie foods
        new_foods_to_check = [
            "Diabetes Oatmeal Bowl",
            "Protein Smoothie", 
            "Avocado Toast",
            "Quinoa Vegetable Bowl",
            "Lentil Rice Bowl",
            "Grilled Salmon with Vegetables"
        ]
        
        print("\n=== CHECKING FOR NEW HIGH-CALORIE FOODS IN DATASET ===")
        found_foods = []
        
        for food_name in new_foods_to_check:
            matching_foods = foods_df[foods_df['food'] == food_name]
            if not matching_foods.empty:
                food_info = matching_foods.iloc[0]
                found_foods.append(f"{food_name} ({food_info['calories']} cal, {food_info['meal']})")
                print(f"✅ Found: {food_name} - {food_info['calories']} cal, {food_info['meal']}, safe_for: {food_info['safe_for']}")
            else:
                print(f"❌ Missing: {food_name}")
        
        print(f"\nFound {len(found_foods)} out of {len(new_foods_to_check)} new foods")
        
        # Check highest calorie foods by meal
        print("\n=== HIGHEST CALORIE FOODS BY MEAL ===")
        for meal in ['morning', 'afternoon', 'dinner']:
            meal_foods = foods_df[foods_df['meal'] == meal].sort_values('calories', ascending=False)
            print(f"\n{meal.upper()} (top 5):")
            for _, food in meal_foods.head(5).iterrows():
                print(f"  - {food['food']}: {food['calories']} cal (safe_for: {food['safe_for']})")
        
        # Check diabetes-safe foods specifically
        print("\n=== DIABETES-SAFE FOODS ===")
        diabetes_foods = foods_df[foods_df['safe_for'].str.contains('diabetes', na=False)]
        print(f"Total diabetes-safe foods: {len(diabetes_foods)}")
        
        # Show highest calorie diabetes-safe foods
        diabetes_high_cal = diabetes_foods.sort_values('calories', ascending=False)
        print("Top 10 highest calorie diabetes-safe foods:")
        for _, food in diabetes_high_cal.head(10).iterrows():
            print(f"  - {food['food']}: {food['calories']} cal ({food['meal']})")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_dataset_loading()