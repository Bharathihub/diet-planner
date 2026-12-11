#!/usr/bin/env python3
"""
Add higher-calorie, medically appropriate foods to meet calorie requirements:
- Diabetes: 1200-1800 calories/day
- BP: 1500-2000 calories/day  
- Obesity: 1200-1500 calories/day
- Heart: 1500-2000 calories/day
- Normal: 1800-2500 calories/day
"""

import pandas as pd

def add_higher_calorie_foods():
    # Read current dataset
    df = pd.read_csv('training_dataset.csv')
    
    # Higher-calorie foods to add
    new_foods = [
        # BREAKFAST - Higher calorie options
        ["Diabetes Oatmeal Bowl", "veg", "morning", 280, 8.0, 45, 6.0, "diabetes,bp,heart,normal", 35],
        ["Protein Smoothie", "veg", "morning", 220, 15.0, 25, 8.0, "diabetes,bp,obesity,heart,normal", 60],
        ["Avocado Toast", "veg", "morning", 320, 8.0, 30, 18.0, "diabetes,bp,heart,normal", 80],
        ["Peanut Butter Toast", "veg", "morning", 280, 12.0, 28, 16.0, "diabetes,bp,heart,normal", 45],
        ["Diabetes Pancakes", "veg", "morning", 250, 8.0, 35, 8.0, "diabetes,bp,heart,normal", 50],
        ["Quinoa Breakfast Bowl", "veg", "morning", 300, 12.0, 45, 8.0, "diabetes,bp,heart,normal", 70],
        ["Nut Mix (30g)", "veg", "morning", 180, 6.0, 6, 15.0, "diabetes,bp,heart,normal", 80],
        ["Cottage Cheese Bowl", "veg", "morning", 200, 20.0, 8, 8.0, "diabetes,bp,obesity,heart,normal", 60],
        ["Diabetes Muesli", "veg", "morning", 260, 8.0, 40, 8.0, "diabetes,bp,heart,normal", 55],
        ["Egg Scramble", "non-veg", "morning", 180, 14.0, 2, 12.0, "diabetes,bp,heart,normal", 30],
        
        # LUNCH - Higher calorie options
        ["Quinoa Vegetable Bowl", "veg", "afternoon", 350, 12.0, 55, 8.0, "diabetes,bp,heart,normal", 85],
        ["Lentil Rice Bowl", "veg", "afternoon", 320, 15.0, 50, 6.0, "diabetes,bp,obesity,heart,normal", 40],
        ["Chicken Rice Bowl", "non-veg", "afternoon", 380, 25.0, 45, 8.0, "diabetes,bp,heart,normal", 120],
        ["Fish Rice Bowl", "non-veg", "afternoon", 360, 22.0, 45, 6.0, "diabetes,bp,heart,normal", 150],
        ["Vegetable Biryani", "veg", "afternoon", 300, 8.0, 55, 6.0, "diabetes,bp,heart,normal", 60],
        ["Paneer Curry with Rice", "veg", "afternoon", 420, 18.0, 50, 15.0, "diabetes,bp,normal", 100],
        ["Dal Rice Combo", "veg", "afternoon", 280, 12.0, 50, 4.0, "diabetes,bp,obesity,heart,normal", 35],
        ["Grilled Chicken Salad", "non-veg", "afternoon", 250, 30.0, 15, 8.0, "diabetes,bp,obesity,heart,normal", 140],
        ["Tuna Salad", "non-veg", "afternoon", 220, 25.0, 10, 8.0, "diabetes,bp,obesity,heart,normal", 120],
        ["Vegetable Pasta", "veg", "afternoon", 280, 10.0, 50, 6.0, "diabetes,bp,heart,normal", 70],
        
        # DINNER - Higher calorie options  
        ["Grilled Salmon with Vegetables", "non-veg", "dinner", 280, 30.0, 15, 12.0, "diabetes,bp,heart,normal", 220],
        ["Baked Chicken with Sweet Potato", "non-veg", "dinner", 300, 32.0, 25, 8.0, "diabetes,bp,heart,normal", 130],
        ["Tofu Stir-fry with Rice", "veg", "dinner", 260, 18.0, 35, 8.0, "diabetes,bp,obesity,heart,normal", 80],
        ["Vegetable Khichdi Bowl", "veg", "dinner", 240, 8.0, 45, 4.0, "diabetes,bp,obesity,heart,normal", 35],
        ["Egg Fried Rice", "non-veg", "dinner", 280, 15.0, 40, 8.0, "diabetes,bp,heart,normal", 45],
        ["Paneer Tikka with Roti", "veg", "dinner", 320, 20.0, 25, 18.0, "diabetes,bp,normal", 90],
        ["Fish Curry with Rice", "non-veg", "dinner", 300, 22.0, 35, 10.0, "diabetes,bp,heart,normal", 140],
        ["Vegetable Curry with Roti", "veg", "dinner", 220, 8.0, 35, 6.0, "diabetes,bp,obesity,heart,normal", 50],
        ["Grilled Vegetables with Quinoa", "veg", "dinner", 240, 10.0, 40, 6.0, "diabetes,bp,obesity,heart,normal", 75],
        ["Chicken Soup with Bread", "non-veg", "dinner", 200, 18.0, 20, 6.0, "diabetes,bp,obesity,heart,normal", 70],
    ]
    
    # Convert to DataFrame
    new_df = pd.DataFrame(new_foods, columns=df.columns)
    
    # Append to existing dataset
    updated_df = pd.concat([df, new_df], ignore_index=True)
    
    # Save updated dataset
    updated_df.to_csv('training_dataset.csv', index=False)
    
    print(f"Added {len(new_foods)} higher-calorie foods to dataset")
    print(f"Total foods now: {len(updated_df)}")
    
    # Show calorie summary by meal
    print("\nCalorie ranges by meal:")
    for meal in ['morning', 'afternoon', 'dinner']:
        meal_foods = updated_df[updated_df['meal'] == meal]
        print(f"{meal.capitalize()}: {meal_foods['calories'].min()}-{meal_foods['calories'].max()} calories")

if __name__ == "__main__":
    add_higher_calorie_foods()