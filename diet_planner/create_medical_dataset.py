#!/usr/bin/env python3

import pandas as pd
import csv

def create_medically_accurate_dataset():
    """
    Create a new medically accurate food dataset
    """
    
    # Medically accurate food assignments
    foods_data = [
        # MORNING FOODS
        # Diabetes-safe (Low GI, high fiber)
        {'food': 'Oats', 'meal': 'morning', 'calories': 150, 'protein': 5, 'carbs': 27, 'fat': 3, 'safe_for': 'diabetes,heart,normal', 'price': 30},
        {'food': 'Green Tea', 'meal': 'morning', 'calories': 2, 'protein': 0, 'carbs': 0, 'fat': 0, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 20},
        {'food': 'Almonds (10 pieces)', 'meal': 'morning', 'calories': 70, 'protein': 3, 'carbs': 3, 'fat': 6, 'safe_for': 'diabetes,heart,normal', 'price': 50},
        {'food': 'Apple', 'meal': 'morning', 'calories': 95, 'protein': 0.5, 'carbs': 25, 'fat': 0.3, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 25},
        {'food': 'Orange', 'meal': 'morning', 'calories': 62, 'protein': 1.2, 'carbs': 15, 'fat': 0.2, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 20},
        {'food': 'Guava', 'meal': 'morning', 'calories': 68, 'protein': 2.6, 'carbs': 14, 'fat': 1, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 30},
        {'food': 'Papaya', 'meal': 'morning', 'calories': 60, 'protein': 0.6, 'carbs': 15, 'fat': 0.1, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 35},
        {'food': 'Blueberries', 'meal': 'morning', 'calories': 80, 'protein': 1, 'carbs': 21, 'fat': 0.5, 'safe_for': 'diabetes,heart,normal', 'price': 80},
        {'food': 'Egg White Omelette', 'meal': 'morning', 'calories': 70, 'protein': 15, 'carbs': 1, 'fat': 0, 'safe_for': 'diabetes,heart,obesity,normal', 'price': 40},
        {'food': 'Lemon Water', 'meal': 'morning', 'calories': 10, 'protein': 0, 'carbs': 2, 'fat': 0, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 5},
        
        # Hypertension/BP safe (High potassium)
        {'food': 'Banana', 'meal': 'morning', 'calories': 105, 'protein': 1.3, 'carbs': 27, 'fat': 0.3, 'safe_for': 'hypertension,bp,normal', 'price': 15},
        {'food': 'Watermelon', 'meal': 'morning', 'calories': 85, 'protein': 1, 'carbs': 21, 'fat': 0.2, 'safe_for': 'hypertension,bp,obesity,normal', 'price': 25},
        
        # High calorie (avoid for obesity/diabetes)
        {'food': 'Mango', 'meal': 'morning', 'calories': 150, 'protein': 1, 'carbs': 35, 'fat': 0.5, 'safe_for': 'normal', 'price': 40},
        {'food': 'Whole Wheat Toast', 'meal': 'morning', 'calories': 120, 'protein': 4, 'carbs': 22, 'fat': 2, 'safe_for': 'diabetes,heart,normal', 'price': 20},
        {'food': 'Idli (2 pieces)', 'meal': 'morning', 'calories': 120, 'protein': 4, 'carbs': 24, 'fat': 1, 'safe_for': 'normal', 'price': 25},
        {'food': 'Dosa', 'meal': 'morning', 'calories': 150, 'protein': 3, 'carbs': 30, 'fat': 3, 'safe_for': 'normal', 'price': 35},
        {'food': 'Upma', 'meal': 'morning', 'calories': 180, 'protein': 5, 'carbs': 30, 'fat': 6, 'safe_for': 'normal', 'price': 30},
        
        # AFTERNOON FOODS
        # Vegetables (generally safe for all conditions)
        {'food': 'Broccoli', 'meal': 'afternoon', 'calories': 55, 'protein': 4.6, 'carbs': 11, 'fat': 0.6, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 60},
        {'food': 'Spinach', 'meal': 'afternoon', 'calories': 40, 'protein': 3, 'carbs': 4, 'fat': 0, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 30},
        {'food': 'Cabbage', 'meal': 'afternoon', 'calories': 25, 'protein': 1.3, 'carbs': 6, 'fat': 0.1, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 20},
        {'food': 'Carrot', 'meal': 'afternoon', 'calories': 50, 'protein': 1, 'carbs': 12, 'fat': 0, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 25},
        {'food': 'Cucumber', 'meal': 'afternoon', 'calories': 45, 'protein': 1, 'carbs': 11, 'fat': 0, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 20},
        {'food': 'Beans', 'meal': 'afternoon', 'calories': 120, 'protein': 8, 'carbs': 22, 'fat': 0.5, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 40},
        {'food': 'Peas', 'meal': 'afternoon', 'calories': 118, 'protein': 8, 'carbs': 21, 'fat': 0.6, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 35},
        
        # Complex carbs
        {'food': 'Brown Rice', 'meal': 'afternoon', 'calories': 220, 'protein': 5, 'carbs': 45, 'fat': 2, 'safe_for': 'diabetes,heart,normal', 'price': 30},
        {'food': 'Quinoa', 'meal': 'afternoon', 'calories': 180, 'protein': 8, 'carbs': 32, 'fat': 3, 'safe_for': 'diabetes,heart,obesity,normal', 'price': 80},
        {'food': 'Dal (Lentils)', 'meal': 'afternoon', 'calories': 180, 'protein': 10, 'carbs': 25, 'fat': 6, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 25},
        {'food': 'Chapati (Whole Wheat)', 'meal': 'afternoon', 'calories': 120, 'protein': 4, 'carbs': 25, 'fat': 2, 'safe_for': 'diabetes,heart,normal', 'price': 15},
        
        # Salads
        {'food': 'Mixed Vegetable Salad', 'meal': 'afternoon', 'calories': 80, 'protein': 3, 'carbs': 15, 'fat': 1, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 50},
        {'food': 'Sprouts Salad', 'meal': 'afternoon', 'calories': 100, 'protein': 7, 'carbs': 20, 'fat': 1, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 30},
        
        # DINNER FOODS
        # Lean proteins (good for most conditions)
        {'food': 'Grilled Chicken Breast', 'meal': 'dinner', 'calories': 200, 'protein': 30, 'carbs': 0, 'fat': 8, 'safe_for': 'diabetes,heart,obesity,normal', 'price': 80},
        {'food': 'Fish (Salmon)', 'meal': 'dinner', 'calories': 200, 'protein': 22, 'carbs': 0, 'fat': 12, 'safe_for': 'diabetes,hypertension,heart,bp,normal', 'price': 120},
        {'food': 'Tofu Curry', 'meal': 'dinner', 'calories': 150, 'protein': 15, 'carbs': 5, 'fat': 8, 'safe_for': 'diabetes,heart,obesity,normal', 'price': 60},
        {'food': 'Egg Curry (2 eggs)', 'meal': 'dinner', 'calories': 180, 'protein': 12, 'carbs': 5, 'fat': 12, 'safe_for': 'diabetes,normal', 'price': 40},
        
        # Light dinners for obesity
        {'food': 'Vegetable Soup', 'meal': 'dinner', 'calories': 80, 'protein': 3, 'carbs': 15, 'fat': 1, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 35},
        {'food': 'Tomato Soup', 'meal': 'dinner', 'calories': 60, 'protein': 2, 'carbs': 12, 'fat': 1, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 30},
        {'food': 'Steamed Vegetables', 'meal': 'dinner', 'calories': 100, 'protein': 4, 'carbs': 20, 'fat': 1, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 40},
        
        # Avoid for heart (high cholesterol/fat)
        {'food': 'Paneer Curry', 'meal': 'dinner', 'calories': 280, 'protein': 18, 'carbs': 10, 'fat': 20, 'safe_for': 'normal', 'price': 70},
        {'food': 'Prawns Curry', 'meal': 'dinner', 'calories': 150, 'protein': 24, 'carbs': 2, 'fat': 5, 'safe_for': 'normal', 'price': 100},
        
        # Heart-healthy options
        {'food': 'Grilled Fish', 'meal': 'dinner', 'calories': 180, 'protein': 25, 'carbs': 0, 'fat': 8, 'safe_for': 'diabetes,hypertension,heart,bp,normal', 'price': 90},
        {'food': 'Mushroom Stir Fry', 'meal': 'dinner', 'calories': 120, 'protein': 5, 'carbs': 15, 'fat': 4, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 50},
        
        # BEVERAGES & OTHERS
        {'food': 'Buttermilk', 'meal': 'afternoon', 'calories': 40, 'protein': 3, 'carbs': 4, 'fat': 1, 'safe_for': 'diabetes,hypertension,heart,obesity,bp,normal', 'price': 15},
        {'food': 'Coconut Water', 'meal': 'afternoon', 'calories': 45, 'protein': 2, 'carbs': 9, 'fat': 0, 'safe_for': 'hypertension,bp,obesity,normal', 'price': 25},
    ]
    
    # Create DataFrame
    df = pd.DataFrame(foods_data)
    
    # Add sample user data for training (simplified)
    training_data = []
    user_id = 1
    
    for condition in ['normal', 'diabetes', 'hypertension', 'heart', 'obesity', 'bp']:
        for _, food_row in df.iterrows():
            if condition in food_row['safe_for']:
                # Add sample training rows
                for i in range(3):  # 3 samples per food-condition pair
                    training_data.append({
                        'user_id': user_id,
                        'age': 35 + i*5,
                        'bmi': 22 + i*2,
                        'condition': condition,
                        'budget': 250 + i*50,
                        'food': food_row['food'],
                        'calories': food_row['calories'],
                        'protein': food_row['protein'],
                        'carbs': food_row['carbs'],
                        'fat': food_row['fat'],
                        'safe_for': food_row['safe_for'],
                        'meal': food_row['meal'],
                        'price': food_row['price'],
                        'rating': 3 + (i % 3)  # Random rating 3-5
                    })
                    user_id += 1
    
    training_df = pd.DataFrame(training_data)
    
    # Save the corrected dataset
    training_df.to_csv('training_dataset_medical.csv', index=False)
    
    print(f"Created medically accurate dataset with {len(training_df)} rows")
    print(f"Unique foods: {training_df['food'].nunique()}")
    print(f"Conditions: {training_df['condition'].unique()}")
    
    # Show food distribution by condition
    print("\nFood distribution by condition:")
    for condition in ['diabetes', 'hypertension', 'heart', 'obesity', 'normal']:
        condition_foods = training_df[training_df['condition'] == condition]['food'].nunique()
        print(f"  {condition}: {condition_foods} unique foods")
    
    return training_df

if __name__ == "__main__":
    print("=== CREATING MEDICALLY ACCURATE DATASET ===\n")
    df = create_medically_accurate_dataset()
    print("\nDataset created successfully!")