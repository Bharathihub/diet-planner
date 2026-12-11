#!/usr/bin/env python3
"""
Add foods for normal/healthy people to the dataset
"""

import pandas as pd

def add_normal_foods():
    """Add comprehensive foods for normal condition"""
    
    print("🍎 Adding foods for normal/healthy people...")
    
    try:
        # Read existing dataset
        df = pd.read_csv("training_dataset.csv")
        
        # Foods that are safe for normal people (comprehensive list)
        normal_foods = [
            # Breakfast foods
            {"food": "Whole Wheat Bread", "calories": 80, "protein": 4, "carbs": 15, "fat": 1, "safe_for": "normal", "meal": "morning", "price": 25},
            {"food": "Milk", "calories": 150, "protein": 8, "carbs": 12, "fat": 8, "safe_for": "normal", "meal": "morning", "price": 30},
            {"food": "Eggs", "calories": 155, "protein": 13, "carbs": 1, "fat": 11, "safe_for": "normal", "meal": "morning", "price": 40},
            {"food": "Banana", "calories": 105, "protein": 1, "carbs": 27, "fat": 0.4, "safe_for": "normal", "meal": "morning", "price": 20},
            {"food": "Apple", "calories": 95, "protein": 0.5, "carbs": 25, "fat": 0.3, "safe_for": "normal", "meal": "morning", "price": 35},
            {"food": "Oats", "calories": 150, "protein": 5, "carbs": 27, "fat": 3, "safe_for": "normal", "meal": "morning", "price": 45},
            {"food": "Yogurt", "calories": 100, "protein": 10, "carbs": 6, "fat": 5, "safe_for": "normal", "meal": "morning", "price": 50},
            {"food": "Almonds", "calories": 160, "protein": 6, "carbs": 6, "fat": 14, "safe_for": "normal", "meal": "morning", "price": 80},
            
            # Lunch foods
            {"food": "Brown Rice", "calories": 110, "protein": 2.5, "carbs": 23, "fat": 0.9, "safe_for": "normal", "meal": "afternoon", "price": 35},
            {"food": "Chicken Breast", "calories": 165, "protein": 31, "carbs": 0, "fat": 3.6, "safe_for": "normal", "meal": "afternoon", "price": 120},
            {"food": "Fish", "calories": 200, "protein": 22, "carbs": 0, "fat": 12, "safe_for": "normal", "meal": "afternoon", "price": 150},
            {"food": "Sweet Potato", "calories": 112, "protein": 2, "carbs": 26, "fat": 0.1, "safe_for": "normal", "meal": "afternoon", "price": 40},
            {"food": "Spinach", "calories": 23, "protein": 2.9, "carbs": 3.6, "fat": 0.4, "safe_for": "normal", "meal": "afternoon", "price": 30},
            {"food": "Tomato", "calories": 18, "protein": 0.9, "carbs": 3.9, "fat": 0.2, "safe_for": "normal", "meal": "afternoon", "price": 25},
            {"food": "Carrot", "calories": 41, "protein": 0.9, "carbs": 10, "fat": 0.2, "safe_for": "normal", "meal": "afternoon", "price": 20},
            {"food": "Quinoa", "calories": 120, "protein": 4.4, "carbs": 22, "fat": 1.9, "safe_for": "normal", "meal": "afternoon", "price": 90},
            
            # Dinner foods
            {"food": "Salmon", "calories": 208, "protein": 22, "carbs": 0, "fat": 12, "safe_for": "normal", "meal": "dinner", "price": 200},
            {"food": "Turkey", "calories": 135, "protein": 25, "carbs": 0, "fat": 3.2, "safe_for": "normal", "meal": "dinner", "price": 180},
            {"food": "Lean Beef", "calories": 250, "protein": 26, "carbs": 0, "fat": 15, "safe_for": "normal", "meal": "dinner", "price": 220},
            {"food": "Pasta", "calories": 131, "protein": 5, "carbs": 25, "fat": 1.1, "safe_for": "normal", "meal": "dinner", "price": 60},
            {"food": "Cheese", "calories": 113, "protein": 7, "carbs": 1, "fat": 9, "safe_for": "normal", "meal": "dinner", "price": 100},
            {"food": "Avocado", "calories": 160, "protein": 2, "carbs": 9, "fat": 15, "safe_for": "normal", "meal": "dinner", "price": 80},
            {"food": "Nuts", "calories": 180, "protein": 4, "carbs": 6, "fat": 16, "safe_for": "normal", "meal": "dinner", "price": 120},
            {"food": "Olive Oil", "calories": 120, "protein": 0, "carbs": 0, "fat": 14, "safe_for": "normal", "meal": "dinner", "price": 150},
        ]
        
        # Create DataFrame for new foods
        new_foods_df = pd.DataFrame(normal_foods)
        
        # Add standard columns
        new_foods_df['user_id'] = 1
        new_foods_df['age'] = 30
        new_foods_df['bmi'] = 22.0
        new_foods_df['condition'] = 'normal'
        new_foods_df['budget'] = 300
        new_foods_df['rating'] = 4
        
        # Reorder columns to match existing dataset
        column_order = df.columns.tolist()
        new_foods_df = new_foods_df[column_order]
        
        # Append to existing dataset
        updated_df = pd.concat([df, new_foods_df], ignore_index=True)
        
        # Save updated dataset
        updated_df.to_csv("training_dataset.csv", index=False)
        
        print(f"✅ Added {len(normal_foods)} foods for normal condition")
        print(f"   Total foods in dataset: {len(updated_df)}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error adding foods: {e}")
        return False

if __name__ == "__main__":
    add_normal_foods()