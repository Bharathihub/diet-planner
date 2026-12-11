import pandas as pd
import csv

# Additional foods to ensure all conditions have good options
additional_foods = [
    # More breakfast options for all conditions
    {"food": "Greek Yogurt", "calories": 100, "protein": 10, "carbs": 6, "fat": 0.4, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "morning", "price": 45},
    {"food": "Quinoa Bowl", "calories": 160, "protein": 6, "carbs": 30, "fat": 2.5, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "morning", "price": 80},
    {"food": "Chia Seeds", "calories": 140, "protein": 5, "carbs": 12, "fat": 9, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "morning", "price": 120},
    {"food": "Avocado Toast", "calories": 180, "protein": 4, "carbs": 15, "fat": 14, "safe_for": "diabetes,bp,heart,obesity", "meal": "morning", "price": 90},
    {"food": "Smoothie Bowl", "calories": 120, "protein": 3, "carbs": 25, "fat": 2, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "morning", "price": 70},
    
    # More lunch options
    {"food": "Quinoa Salad", "calories": 180, "protein": 8, "carbs": 32, "fat": 3, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "afternoon", "price": 85},
    {"food": "Lentil Soup", "calories": 140, "protein": 9, "carbs": 22, "fat": 1, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "afternoon", "price": 60},
    {"food": "Vegetable Curry", "calories": 160, "protein": 6, "carbs": 20, "fat": 7, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "afternoon", "price": 75},
    {"food": "Chickpea Salad", "calories": 170, "protein": 8, "carbs": 25, "fat": 4, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "afternoon", "price": 55},
    {"food": "Millet Khichdi", "calories": 150, "protein": 5, "carbs": 28, "fat": 2, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "afternoon", "price": 50},
    
    # More dinner options - especially for hypertension
    {"food": "Grilled Fish", "calories": 180, "protein": 25, "carbs": 0, "fat": 8, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "dinner", "price": 95},
    {"food": "Steamed Vegetables", "calories": 80, "protein": 3, "carbs": 15, "fat": 1, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "dinner", "price": 40},
    {"food": "Quinoa Pilaf", "calories": 170, "protein": 6, "carbs": 30, "fat": 3, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "dinner", "price": 70},
    {"food": "Lentil Dal", "calories": 160, "protein": 12, "carbs": 20, "fat": 4, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "dinner", "price": 45},
    {"food": "Baked Chicken", "calories": 220, "protein": 28, "carbs": 0, "fat": 11, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "dinner", "price": 85},
    {"food": "Mushroom Stir Fry", "calories": 90, "protein": 4, "carbs": 12, "fat": 3, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "dinner", "price": 55},
    {"food": "Cauliflower Rice", "calories": 60, "protein": 3, "carbs": 10, "fat": 1, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "dinner", "price": 35},
    {"food": "Zucchini Noodles", "calories": 70, "protein": 3, "carbs": 12, "fat": 1, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "dinner", "price": 45},
    {"food": "Herb Crusted Salmon", "calories": 210, "protein": 24, "carbs": 2, "fat": 12, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "dinner", "price": 120},
    {"food": "Vegetable Stew", "calories": 110, "protein": 4, "carbs": 18, "fat": 2, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "dinner", "price": 50},
    {"food": "Grilled Paneer", "calories": 190, "protein": 14, "carbs": 5, "fat": 13, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "dinner", "price": 65},
    {"food": "Spinach Curry", "calories": 85, "protein": 5, "carbs": 8, "fat": 4, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "dinner", "price": 40},
    
    # Additional options for specific conditions
    {"food": "Methi Paratha", "calories": 140, "protein": 5, "carbs": 22, "fat": 4, "safe_for": "diabetes,bp,heart,obesity", "meal": "morning", "price": 35},
    {"food": "Moong Dal Cheela", "calories": 120, "protein": 8, "carbs": 15, "fat": 3, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "morning", "price": 30},
    {"food": "Vegetable Upma", "calories": 150, "protein": 4, "carbs": 25, "fat": 4, "safe_for": "diabetes,bp,heart,obesity,hypertension", "meal": "morning", "price": 40},
]

def add_foods_to_dataset():
    """Add new foods to the training dataset"""
    
    # Read existing dataset
    existing_df = pd.read_csv("training_dataset.csv")
    
    # Get the last user_id and create new entries
    last_user_id = existing_df['user_id'].max()
    new_user_id = last_user_id + 1
    
    new_rows = []
    
    for food in additional_foods:
        # Create a sample user profile for the new food
        new_row = {
            'user_id': new_user_id,
            'age': 30,
            'bmi': 22.5,
            'condition': 'normal',
            'budget': 300,
            'food': food['food'],
            'calories': food['calories'],
            'protein': food['protein'],
            'carbs': food['carbs'],
            'fat': food['fat'],
            'safe_for': food['safe_for'],
            'meal': food['meal'],
            'price': food['price'],
            'rating': 4  # Default good rating
        }
        new_rows.append(new_row)
    
    # Create DataFrame from new rows
    new_df = pd.DataFrame(new_rows)
    
    # Append to existing dataset
    updated_df = pd.concat([existing_df, new_df], ignore_index=True)
    
    # Save back to CSV
    updated_df.to_csv("training_dataset.csv", index=False)
    
    print(f"✅ Added {len(new_rows)} new food entries to the dataset")
    print(f"Total dataset size: {len(updated_df)} rows")
    
    return len(new_rows)

if __name__ == "__main__":
    add_foods_to_dataset()