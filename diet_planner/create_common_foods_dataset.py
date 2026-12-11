#!/usr/bin/env python3

import pandas as pd

def create_common_foods_dataset():
    """
    Create a dataset with common, recognizable foods that people actually eat
    """
    
    # Common foods that people recognize and eat regularly
    common_foods = {
        'diabetes': {
            'morning': [
                {'food': 'Oats', 'calories': 150, 'protein': 5, 'carbs': 27, 'fat': 3, 'price': 30},
                {'food': 'Brown Bread', 'calories': 120, 'protein': 4, 'carbs': 22, 'fat': 2, 'price': 25},
                {'food': 'Boiled Egg', 'calories': 78, 'protein': 6, 'carbs': 1, 'fat': 5, 'price': 15},
                {'food': 'Apple', 'calories': 95, 'protein': 0.5, 'carbs': 25, 'fat': 0.3, 'price': 20},
                {'food': 'Orange', 'calories': 62, 'protein': 1.2, 'carbs': 15, 'fat': 0.2, 'price': 18},
                {'food': 'Almonds', 'calories': 160, 'protein': 6, 'carbs': 6, 'fat': 14, 'price': 80},
                {'food': 'Green Tea', 'calories': 2, 'protein': 0, 'carbs': 0, 'fat': 0, 'price': 20},
                {'food': 'Milk (Low Fat)', 'calories': 80, 'protein': 8, 'carbs': 12, 'fat': 2, 'price': 25},
                {'food': 'Yogurt (Plain)', 'calories': 100, 'protein': 10, 'carbs': 12, 'fat': 4, 'price': 40},
                {'food': 'Guava', 'calories': 68, 'protein': 2.6, 'carbs': 14, 'fat': 1, 'price': 25},
            ],
            'afternoon': [
                {'food': 'Brown Rice', 'calories': 220, 'protein': 5, 'carbs': 45, 'fat': 2, 'price': 30},
                {'food': 'Dal', 'calories': 180, 'protein': 10, 'carbs': 25, 'fat': 6, 'price': 25},
                {'food': 'Roti', 'calories': 120, 'protein': 4, 'carbs': 25, 'fat': 2, 'price': 15},
                {'food': 'Spinach', 'calories': 40, 'protein': 3, 'carbs': 4, 'fat': 0, 'price': 20},
                {'food': 'Broccoli', 'calories': 55, 'protein': 4.6, 'carbs': 11, 'fat': 0.6, 'price': 50},
                {'food': 'Carrot', 'calories': 50, 'protein': 1, 'carbs': 12, 'fat': 0, 'price': 15},
                {'food': 'Beans', 'calories': 120, 'protein': 8, 'carbs': 22, 'fat': 0.5, 'price': 30},
                {'food': 'Cabbage', 'calories': 25, 'protein': 1.3, 'carbs': 6, 'fat': 0.1, 'price': 15},
                {'food': 'Cucumber', 'calories': 45, 'protein': 1, 'carbs': 11, 'fat': 0, 'price': 12},
                {'food': 'Tomato', 'calories': 32, 'protein': 1.6, 'carbs': 7, 'fat': 0.4, 'price': 20},
                {'food': 'Onion', 'calories': 40, 'protein': 1.1, 'carbs': 9, 'fat': 0.1, 'price': 15},
                {'food': 'Mixed Salad', 'calories': 80, 'protein': 3, 'carbs': 15, 'fat': 1, 'price': 35},
            ],
            'dinner': [
                {'food': 'Grilled Chicken', 'calories': 200, 'protein': 30, 'carbs': 0, 'fat': 8, 'price': 80},
                {'food': 'Fish Curry', 'calories': 180, 'protein': 25, 'carbs': 5, 'fat': 8, 'price': 100},
                {'food': 'Paneer', 'calories': 200, 'protein': 18, 'carbs': 6, 'fat': 14, 'price': 60},
                {'food': 'Vegetable Curry', 'calories': 120, 'protein': 4, 'carbs': 20, 'fat': 4, 'price': 40},
                {'food': 'Soup', 'calories': 80, 'protein': 3, 'carbs': 15, 'fat': 1, 'price': 30},
                {'food': 'Egg Curry', 'calories': 180, 'protein': 12, 'carbs': 8, 'fat': 12, 'price': 35},
            ]
        },
        
        'heart': {
            'morning': [
                {'food': 'Oats', 'calories': 150, 'protein': 5, 'carbs': 27, 'fat': 3, 'price': 30},
                {'food': 'Walnuts', 'calories': 180, 'protein': 4, 'carbs': 4, 'fat': 18, 'price': 120},
                {'food': 'Apple', 'calories': 95, 'protein': 0.5, 'carbs': 25, 'fat': 0.3, 'price': 20},
                {'food': 'Orange', 'calories': 62, 'protein': 1.2, 'carbs': 15, 'fat': 0.2, 'price': 18},
                {'food': 'Papaya', 'calories': 60, 'protein': 0.6, 'carbs': 15, 'fat': 0.1, 'price': 25},
                {'food': 'Green Tea', 'calories': 2, 'protein': 0, 'carbs': 0, 'fat': 0, 'price': 20},
                {'food': 'Boiled Egg White', 'calories': 50, 'protein': 11, 'carbs': 1, 'fat': 0, 'price': 15},
                {'food': 'Brown Bread', 'calories': 120, 'protein': 4, 'carbs': 22, 'fat': 2, 'price': 25},
                {'food': 'Avocado', 'calories': 160, 'protein': 2, 'carbs': 9, 'fat': 15, 'price': 80},
                {'food': 'Berries', 'calories': 80, 'protein': 1, 'carbs': 21, 'fat': 0.5, 'price': 100},
            ],
            'afternoon': [
                {'food': 'Brown Rice', 'calories': 220, 'protein': 5, 'carbs': 45, 'fat': 2, 'price': 30},
                {'food': 'Dal', 'calories': 180, 'protein': 10, 'carbs': 25, 'fat': 6, 'price': 25},
                {'food': 'Spinach', 'calories': 40, 'protein': 3, 'carbs': 4, 'fat': 0, 'price': 20},
                {'food': 'Broccoli', 'calories': 55, 'protein': 4.6, 'carbs': 11, 'fat': 0.6, 'price': 50},
                {'food': 'Carrot', 'calories': 50, 'protein': 1, 'carbs': 12, 'fat': 0, 'price': 15},
                {'food': 'Beans', 'calories': 120, 'protein': 8, 'carbs': 22, 'fat': 0.5, 'price': 30},
                {'food': 'Olive Oil Salad', 'calories': 120, 'protein': 2, 'carbs': 10, 'fat': 10, 'price': 50},
                {'food': 'Quinoa', 'calories': 180, 'protein': 8, 'carbs': 32, 'fat': 3, 'price': 80},
                {'food': 'Sweet Potato', 'calories': 100, 'protein': 2, 'carbs': 23, 'fat': 0, 'price': 25},
                {'food': 'Beetroot', 'calories': 75, 'protein': 3, 'carbs': 17, 'fat': 0, 'price': 30},
            ],
            'dinner': [
                {'food': 'Grilled Fish', 'calories': 180, 'protein': 25, 'carbs': 0, 'fat': 8, 'price': 120},
                {'food': 'Salmon', 'calories': 200, 'protein': 22, 'carbs': 0, 'fat': 12, 'price': 200},
                {'food': 'Grilled Chicken', 'calories': 200, 'protein': 30, 'carbs': 0, 'fat': 8, 'price': 80},
                {'food': 'Vegetable Soup', 'calories': 80, 'protein': 3, 'carbs': 15, 'fat': 1, 'price': 30},
                {'food': 'Steamed Vegetables', 'calories': 100, 'protein': 4, 'carbs': 20, 'fat': 1, 'price': 40},
                {'food': 'Mushroom Curry', 'calories': 120, 'protein': 5, 'carbs': 15, 'fat': 4, 'price': 50},
            ]
        },
        
        'obesity': {
            'morning': [
                {'food': 'Green Tea', 'calories': 2, 'protein': 0, 'carbs': 0, 'fat': 0, 'price': 20},
                {'food': 'Black Coffee', 'calories': 5, 'protein': 0, 'carbs': 0, 'fat': 0, 'price': 15},
                {'food': 'Apple', 'calories': 95, 'protein': 0.5, 'carbs': 25, 'fat': 0.3, 'price': 20},
                {'food': 'Orange', 'calories': 62, 'protein': 1.2, 'carbs': 15, 'fat': 0.2, 'price': 18},
                {'food': 'Papaya', 'calories': 60, 'protein': 0.6, 'carbs': 15, 'fat': 0.1, 'price': 25},
                {'food': 'Watermelon', 'calories': 85, 'protein': 1, 'carbs': 21, 'fat': 0.2, 'price': 30},
                {'food': 'Boiled Egg White', 'calories': 50, 'protein': 11, 'carbs': 1, 'fat': 0, 'price': 15},
                {'food': 'Oats (Small)', 'calories': 100, 'protein': 3, 'carbs': 18, 'fat': 2, 'price': 30},
                {'food': 'Cucumber', 'calories': 45, 'protein': 1, 'carbs': 11, 'fat': 0, 'price': 12},
                {'food': 'Lemon Water', 'calories': 10, 'protein': 0, 'carbs': 2, 'fat': 0, 'price': 5},
            ],
            'afternoon': [
                {'food': 'Vegetable Salad', 'calories': 60, 'protein': 2, 'carbs': 12, 'fat': 1, 'price': 30},
                {'food': 'Spinach', 'calories': 40, 'protein': 3, 'carbs': 4, 'fat': 0, 'price': 20},
                {'food': 'Broccoli', 'calories': 55, 'protein': 4.6, 'carbs': 11, 'fat': 0.6, 'price': 50},
                {'food': 'Cabbage', 'calories': 25, 'protein': 1.3, 'carbs': 6, 'fat': 0.1, 'price': 15},
                {'food': 'Carrot', 'calories': 50, 'protein': 1, 'carbs': 12, 'fat': 0, 'price': 15},
                {'food': 'Cucumber', 'calories': 45, 'protein': 1, 'carbs': 11, 'fat': 0, 'price': 12},
                {'food': 'Tomato', 'calories': 32, 'protein': 1.6, 'carbs': 7, 'fat': 0.4, 'price': 20},
                {'food': 'Dal (Small)', 'calories': 120, 'protein': 8, 'carbs': 18, 'fat': 3, 'price': 25},
                {'food': 'Brown Rice (Small)', 'calories': 150, 'protein': 3, 'carbs': 30, 'fat': 1, 'price': 30},
                {'food': 'Vegetable Soup', 'calories': 60, 'protein': 2, 'carbs': 12, 'fat': 1, 'price': 25},
            ],
            'dinner': [
                {'food': 'Grilled Chicken (Small)', 'calories': 150, 'protein': 25, 'carbs': 0, 'fat': 5, 'price': 70},
                {'food': 'Fish (Grilled)', 'calories': 140, 'protein': 20, 'carbs': 0, 'fat': 6, 'price': 90},
                {'food': 'Vegetable Soup', 'calories': 60, 'protein': 2, 'carbs': 12, 'fat': 1, 'price': 25},
                {'food': 'Steamed Vegetables', 'calories': 80, 'protein': 3, 'carbs': 16, 'fat': 1, 'price': 35},
                {'food': 'Salad', 'calories': 50, 'protein': 2, 'carbs': 10, 'fat': 1, 'price': 25},
                {'food': 'Boiled Egg', 'calories': 78, 'protein': 6, 'carbs': 1, 'fat': 5, 'price': 15},
            ]
        },
        
        'hypertension': {
            'morning': [
                {'food': 'Banana', 'calories': 105, 'protein': 1.3, 'carbs': 27, 'fat': 0.3, 'price': 15},
                {'food': 'Orange', 'calories': 62, 'protein': 1.2, 'carbs': 15, 'fat': 0.2, 'price': 18},
                {'food': 'Papaya', 'calories': 60, 'protein': 0.6, 'carbs': 15, 'fat': 0.1, 'price': 25},
                {'food': 'Watermelon', 'calories': 85, 'protein': 1, 'carbs': 21, 'fat': 0.2, 'price': 30},
                {'food': 'Coconut Water', 'calories': 45, 'protein': 2, 'carbs': 9, 'fat': 0, 'price': 25},
                {'food': 'Oats', 'calories': 150, 'protein': 5, 'carbs': 27, 'fat': 3, 'price': 30},
                {'food': 'Almonds (Unsalted)', 'calories': 160, 'protein': 6, 'carbs': 6, 'fat': 14, 'price': 80},
                {'food': 'Milk (Low Fat)', 'calories': 80, 'protein': 8, 'carbs': 12, 'fat': 2, 'price': 25},
                {'food': 'Green Tea', 'calories': 2, 'protein': 0, 'carbs': 0, 'fat': 0, 'price': 20},
            ],
            'afternoon': [
                {'food': 'Sweet Potato', 'calories': 100, 'protein': 2, 'carbs': 23, 'fat': 0, 'price': 25},
                {'food': 'Spinach', 'calories': 40, 'protein': 3, 'carbs': 4, 'fat': 0, 'price': 20},
                {'food': 'Beans', 'calories': 120, 'protein': 8, 'carbs': 22, 'fat': 0.5, 'price': 30},
                {'food': 'Carrot', 'calories': 50, 'protein': 1, 'carbs': 12, 'fat': 0, 'price': 15},
                {'food': 'Beetroot', 'calories': 75, 'protein': 3, 'carbs': 17, 'fat': 0, 'price': 30},
                {'food': 'Potato (Boiled)', 'calories': 130, 'protein': 3, 'carbs': 30, 'fat': 0, 'price': 20},
                {'food': 'Brown Rice', 'calories': 220, 'protein': 5, 'carbs': 45, 'fat': 2, 'price': 30},
                {'food': 'Dal', 'calories': 180, 'protein': 10, 'carbs': 25, 'fat': 6, 'price': 25},
                {'food': 'Avocado', 'calories': 160, 'protein': 2, 'carbs': 9, 'fat': 15, 'price': 80},
            ],
            'dinner': [
                {'food': 'Grilled Fish', 'calories': 180, 'protein': 25, 'carbs': 0, 'fat': 8, 'price': 120},
                {'food': 'Grilled Chicken', 'calories': 200, 'protein': 30, 'carbs': 0, 'fat': 8, 'price': 80},
                {'food': 'Vegetable Curry', 'calories': 120, 'protein': 4, 'carbs': 20, 'fat': 4, 'price': 40},
                {'food': 'Quinoa', 'calories': 180, 'protein': 8, 'carbs': 32, 'fat': 3, 'price': 80},
                {'food': 'Steamed Vegetables', 'calories': 100, 'protein': 4, 'carbs': 20, 'fat': 1, 'price': 40},
                {'food': 'Herbal Tea', 'calories': 5, 'protein': 0, 'carbs': 1, 'fat': 0, 'price': 30},
            ]
        },
        
        'normal': {
            'morning': [
                {'food': 'Bread Toast', 'calories': 120, 'protein': 4, 'carbs': 22, 'fat': 2, 'price': 20},
                {'food': 'Butter', 'calories': 100, 'protein': 0, 'carbs': 0, 'fat': 11, 'price': 30},
                {'food': 'Scrambled Eggs', 'calories': 140, 'protein': 12, 'carbs': 2, 'fat': 10, 'price': 40},
                {'food': 'Milk', 'calories': 150, 'protein': 8, 'carbs': 12, 'fat': 8, 'price': 25},
                {'food': 'Banana', 'calories': 105, 'protein': 1.3, 'carbs': 27, 'fat': 0.3, 'price': 15},
                {'food': 'Apple', 'calories': 95, 'protein': 0.5, 'carbs': 25, 'fat': 0.3, 'price': 20},
                {'food': 'Orange Juice', 'calories': 110, 'protein': 2, 'carbs': 26, 'fat': 0, 'price': 35},
                {'food': 'Cereal', 'calories': 130, 'protein': 3, 'carbs': 27, 'fat': 2, 'price': 40},
                {'food': 'Pancakes', 'calories': 200, 'protein': 5, 'carbs': 30, 'fat': 7, 'price': 50},
                {'food': 'Tea', 'calories': 20, 'protein': 0, 'carbs': 5, 'fat': 0, 'price': 15},
                {'food': 'Coffee', 'calories': 25, 'protein': 0, 'carbs': 6, 'fat': 0, 'price': 20},
            ],
            'afternoon': [
                {'food': 'Rice', 'calories': 200, 'protein': 4, 'carbs': 44, 'fat': 0.5, 'price': 25},
                {'food': 'Dal', 'calories': 180, 'protein': 10, 'carbs': 25, 'fat': 6, 'price': 25},
                {'food': 'Roti', 'calories': 120, 'protein': 4, 'carbs': 25, 'fat': 2, 'price': 15},
                {'food': 'Chicken Curry', 'calories': 250, 'protein': 25, 'carbs': 8, 'fat': 15, 'price': 90},
                {'food': 'Vegetable Curry', 'calories': 120, 'protein': 4, 'carbs': 20, 'fat': 4, 'price': 40},
                {'food': 'Fish Curry', 'calories': 200, 'protein': 22, 'carbs': 8, 'fat': 10, 'price': 100},
                {'food': 'Paneer Curry', 'calories': 280, 'protein': 18, 'carbs': 10, 'fat': 20, 'price': 70},
                {'food': 'Biryani', 'calories': 300, 'protein': 15, 'carbs': 45, 'fat': 10, 'price': 80},
                {'food': 'Pasta', 'calories': 200, 'protein': 7, 'carbs': 40, 'fat': 2, 'price': 50},
                {'food': 'Pizza', 'calories': 250, 'protein': 12, 'carbs': 30, 'fat': 10, 'price': 120},
                {'food': 'Sandwich', 'calories': 200, 'protein': 8, 'carbs': 30, 'fat': 6, 'price': 60},
            ],
            'dinner': [
                {'food': 'Chicken', 'calories': 250, 'protein': 25, 'carbs': 0, 'fat': 15, 'price': 80},
                {'food': 'Fish', 'calories': 180, 'protein': 22, 'carbs': 0, 'fat': 8, 'price': 100},
                {'food': 'Mutton', 'calories': 300, 'protein': 26, 'carbs': 0, 'fat': 21, 'price': 150},
                {'food': 'Egg Curry', 'calories': 180, 'protein': 12, 'carbs': 8, 'fat': 12, 'price': 35},
                {'food': 'Vegetable Curry', 'calories': 120, 'protein': 4, 'carbs': 20, 'fat': 4, 'price': 40},
                {'food': 'Soup', 'calories': 80, 'protein': 3, 'carbs': 15, 'fat': 1, 'price': 30},
                {'food': 'Salad', 'calories': 60, 'protein': 2, 'carbs': 12, 'fat': 1, 'price': 25},
                {'food': 'Ice Cream', 'calories': 200, 'protein': 4, 'carbs': 24, 'fat': 10, 'price': 50},
            ]
        }
    }
    
    # Create training dataset
    training_data = []
    user_id = 1
    
    for condition, meals in common_foods.items():
        for meal_type, foods in meals.items():
            for food_data in foods:
                # Create multiple training samples for each food
                for i in range(2):  # Reduced to 2 samples per food to keep dataset manageable
                    training_data.append({
                        'user_id': user_id,
                        'age': 30 + i*15,
                        'bmi': 22 + i*3,
                        'condition': condition,
                        'budget': 200 + i*150,
                        'food': food_data['food'],
                        'calories': food_data['calories'],
                        'protein': food_data['protein'],
                        'carbs': food_data['carbs'],
                        'fat': food_data['fat'],
                        'safe_for': condition,  # Only safe for this specific condition
                        'meal': meal_type,
                        'price': food_data['price'],
                        'rating': 3 + (i % 3)
                    })
                    user_id += 1
    
    # Create DataFrame and save
    df = pd.DataFrame(training_data)
    df.to_csv('training_dataset_common.csv', index=False)
    
    print(f"Created common foods dataset with {len(df)} rows")
    print(f"Unique foods: {df['food'].nunique()}")
    
    # Show food counts by condition
    print("\nFood distribution by condition:")
    for condition in common_foods.keys():
        condition_foods_count = df[df['condition'] == condition]['food'].nunique()
        print(f"  {condition}: {condition_foods_count} unique foods")
        sample_foods = df[df['condition'] == condition]['food'].unique()[:5]
        print(f"    Sample: {list(sample_foods)}")
    
    return df

if __name__ == "__main__":
    print("=== CREATING COMMON FOODS DATASET ===\n")
    create_common_foods_dataset()
    print("\nCommon foods dataset created successfully!")