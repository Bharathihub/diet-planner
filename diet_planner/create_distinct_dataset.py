#!/usr/bin/env python3

import pandas as pd

def create_distinct_medical_dataset():
    """
    Create a dataset with more distinct foods for each condition
    """
    
    # Define condition-specific foods with minimal overlap
    condition_foods = {
        'diabetes': {
            'morning': [
                {'food': 'Steel Cut Oats', 'calories': 150, 'protein': 5, 'carbs': 27, 'fat': 3, 'price': 40},
                {'food': 'Chia Seed Pudding', 'calories': 120, 'protein': 4, 'carbs': 12, 'fat': 8, 'price': 60},
                {'food': 'Almond Milk', 'calories': 40, 'protein': 1, 'carbs': 2, 'fat': 3, 'price': 50},
                {'food': 'Berries Mix', 'calories': 70, 'protein': 1, 'carbs': 18, 'fat': 0.5, 'price': 80},
                {'food': 'Greek Yogurt (Plain)', 'calories': 100, 'protein': 17, 'carbs': 6, 'fat': 0, 'price': 60},
                {'food': 'Flaxseed', 'calories': 55, 'protein': 2, 'carbs': 3, 'fat': 4, 'price': 70},
                {'food': 'Cinnamon Tea', 'calories': 2, 'protein': 0, 'carbs': 0, 'fat': 0, 'price': 25},
            ],
            'afternoon': [
                {'food': 'Quinoa Salad', 'calories': 180, 'protein': 8, 'carbs': 32, 'fat': 3, 'price': 90},
                {'food': 'Cauliflower Rice', 'calories': 25, 'protein': 2, 'carbs': 5, 'fat': 0, 'price': 40},
                {'food': 'Lentil Soup', 'calories': 160, 'protein': 12, 'carbs': 28, 'fat': 1, 'price': 35},
                {'food': 'Kale Salad', 'calories': 50, 'protein': 3, 'carbs': 10, 'fat': 1, 'price': 45},
                {'food': 'Chickpea Curry', 'calories': 140, 'protein': 8, 'carbs': 22, 'fat': 3, 'price': 40},
                {'food': 'Bitter Gourd', 'calories': 20, 'protein': 1, 'carbs': 4, 'fat': 0, 'price': 30},
                {'food': 'Methi Leaves', 'calories': 30, 'protein': 3, 'carbs': 6, 'fat': 0, 'price': 25},
            ],
            'dinner': [
                {'food': 'Grilled Salmon', 'calories': 200, 'protein': 25, 'carbs': 0, 'fat': 10, 'price': 150},
                {'food': 'Steamed Broccoli', 'calories': 55, 'protein': 4, 'carbs': 11, 'fat': 1, 'price': 50},
                {'food': 'Tofu Stir Fry', 'calories': 120, 'protein': 12, 'carbs': 8, 'fat': 6, 'price': 70},
                {'food': 'Zucchini Noodles', 'calories': 40, 'protein': 3, 'carbs': 8, 'fat': 0, 'price': 60},
                {'food': 'Cabbage Soup', 'calories': 35, 'protein': 2, 'carbs': 8, 'fat': 0, 'price': 30},
            ]
        },
        
        'heart': {
            'morning': [
                {'food': 'Oatmeal with Walnuts', 'calories': 180, 'protein': 6, 'carbs': 30, 'fat': 6, 'price': 50},
                {'food': 'Green Smoothie', 'calories': 120, 'protein': 3, 'carbs': 25, 'fat': 2, 'price': 70},
                {'food': 'Avocado Toast', 'calories': 200, 'protein': 6, 'carbs': 20, 'fat': 12, 'price': 80},
                {'food': 'Pomegranate Juice', 'calories': 80, 'protein': 1, 'carbs': 20, 'fat': 0, 'price': 60},
                {'food': 'Omega-3 Eggs', 'calories': 90, 'protein': 8, 'carbs': 1, 'fat': 6, 'price': 50},
                {'food': 'Dark Chocolate (70%)', 'calories': 60, 'protein': 1, 'carbs': 8, 'fat': 4, 'price': 40},
            ],
            'afternoon': [
                {'food': 'Salmon Salad', 'calories': 220, 'protein': 20, 'carbs': 8, 'fat': 12, 'price': 120},
                {'food': 'Olive Oil Dressing', 'calories': 40, 'protein': 0, 'carbs': 0, 'fat': 4, 'price': 30},
                {'food': 'Spinach Soup', 'calories': 60, 'protein': 4, 'carbs': 8, 'fat': 2, 'price': 40},
                {'food': 'Artichoke Hearts', 'calories': 45, 'protein': 3, 'carbs': 10, 'fat': 0, 'price': 70},
                {'food': 'Red Wine (1 glass)', 'calories': 85, 'protein': 0, 'carbs': 3, 'fat': 0, 'price': 100},
                {'food': 'Beet Salad', 'calories': 75, 'protein': 3, 'carbs': 17, 'fat': 0, 'price': 50},
            ],
            'dinner': [
                {'food': 'Grilled Mackerel', 'calories': 180, 'protein': 20, 'carbs': 0, 'fat': 10, 'price': 100},
                {'food': 'Asparagus', 'calories': 40, 'protein': 4, 'carbs': 8, 'fat': 0, 'price': 80},
                {'food': 'Garlic Roasted Vegetables', 'calories': 100, 'protein': 3, 'carbs': 20, 'fat': 2, 'price': 60},
                {'food': 'Herbal Tea', 'calories': 2, 'protein': 0, 'carbs': 0, 'fat': 0, 'price': 30},
            ]
        },
        
        'obesity': {
            'morning': [
                {'food': 'Black Coffee', 'calories': 5, 'protein': 0, 'carbs': 0, 'fat': 0, 'price': 15},
                {'food': 'Grapefruit', 'calories': 40, 'protein': 1, 'carbs': 10, 'fat': 0, 'price': 35},
                {'food': 'Cucumber Water', 'calories': 8, 'protein': 0, 'carbs': 2, 'fat': 0, 'price': 10},
                {'food': 'Celery Sticks', 'calories': 15, 'protein': 1, 'carbs': 3, 'fat': 0, 'price': 25},
                {'food': 'Protein Shake', 'calories': 120, 'protein': 25, 'carbs': 3, 'fat': 1, 'price': 80},
                {'food': 'Lemon Water', 'calories': 10, 'protein': 0, 'carbs': 2, 'fat': 0, 'price': 5},
            ],
            'afternoon': [
                {'food': 'Vegetable Broth', 'calories': 20, 'protein': 2, 'carbs': 4, 'fat': 0, 'price': 25},
                {'food': 'Cucumber Salad', 'calories': 30, 'protein': 1, 'carbs': 7, 'fat': 0, 'price': 30},
                {'food': 'Lettuce Wraps', 'calories': 25, 'protein': 2, 'carbs': 5, 'fat': 0, 'price': 35},
                {'food': 'Radish Salad', 'calories': 20, 'protein': 1, 'carbs': 4, 'fat': 0, 'price': 20},
                {'food': 'Cabbage Rolls', 'calories': 60, 'protein': 3, 'carbs': 12, 'fat': 1, 'price': 40},
                {'food': 'Konjac Noodles', 'calories': 10, 'protein': 0, 'carbs': 3, 'fat': 0, 'price': 50},
            ],
            'dinner': [
                {'food': 'Grilled Chicken (skinless)', 'calories': 140, 'protein': 26, 'carbs': 0, 'fat': 3, 'price': 70},
                {'food': 'Steamed Vegetables', 'calories': 50, 'protein': 2, 'carbs': 12, 'fat': 0, 'price': 40},
                {'food': 'Clear Soup', 'calories': 30, 'protein': 2, 'carbs': 6, 'fat': 0, 'price': 25},
                {'food': 'Shirataki Noodles', 'calories': 15, 'protein': 1, 'carbs': 4, 'fat': 0, 'price': 60},
            ]
        },
        
        'hypertension': {
            'morning': [
                {'food': 'Banana Smoothie', 'calories': 150, 'protein': 4, 'carbs': 35, 'fat': 1, 'price': 40},
                {'food': 'Potassium-rich Juice', 'calories': 100, 'protein': 2, 'carbs': 24, 'fat': 0, 'price': 50},
                {'food': 'Unsalted Nuts', 'calories': 160, 'protein': 6, 'carbs': 6, 'fat': 14, 'price': 80},
                {'food': 'Coconut Water', 'calories': 45, 'protein': 2, 'carbs': 9, 'fat': 0, 'price': 30},
                {'food': 'Melon Slices', 'calories': 60, 'protein': 1, 'carbs': 15, 'fat': 0, 'price': 35},
            ],
            'afternoon': [
                {'food': 'Sweet Potato', 'calories': 100, 'protein': 2, 'carbs': 23, 'fat': 0, 'price': 25},
                {'food': 'Spinach Salad', 'calories': 40, 'protein': 3, 'carbs': 4, 'fat': 0, 'price': 35},
                {'food': 'Avocado Salad', 'calories': 160, 'protein': 2, 'carbs': 9, 'fat': 15, 'price': 70},
                {'food': 'Baked Potato', 'calories': 130, 'protein': 3, 'carbs': 30, 'fat': 0, 'price': 20},
                {'food': 'Tomato Juice (low sodium)', 'calories': 35, 'protein': 2, 'carbs': 8, 'fat': 0, 'price': 40},
            ],
            'dinner': [
                {'food': 'Herb-crusted Fish', 'calories': 160, 'protein': 22, 'carbs': 2, 'fat': 7, 'price': 90},
                {'food': 'Roasted Vegetables', 'calories': 80, 'protein': 3, 'carbs': 18, 'fat': 1, 'price': 50},
                {'food': 'Quinoa Pilaf', 'calories': 170, 'protein': 6, 'carbs': 30, 'fat': 3, 'price': 60},
                {'food': 'Herbal Infusion', 'calories': 5, 'protein': 0, 'carbs': 1, 'fat': 0, 'price': 20},
            ]
        },
        
        'normal': {
            'morning': [
                {'food': 'Whole Wheat Toast', 'calories': 120, 'protein': 4, 'carbs': 22, 'fat': 2, 'price': 20},
                {'food': 'Scrambled Eggs', 'calories': 140, 'protein': 12, 'carbs': 2, 'fat': 10, 'price': 40},
                {'food': 'Orange Juice', 'calories': 110, 'protein': 2, 'carbs': 26, 'fat': 0, 'price': 35},
                {'food': 'Butter', 'calories': 100, 'protein': 0, 'carbs': 0, 'fat': 11, 'price': 30},
                {'food': 'Milk', 'calories': 150, 'protein': 8, 'carbs': 12, 'fat': 8, 'price': 25},
                {'food': 'Cereal', 'calories': 130, 'protein': 3, 'carbs': 27, 'fat': 2, 'price': 40},
                {'food': 'Pancakes', 'calories': 200, 'protein': 5, 'carbs': 30, 'fat': 7, 'price': 50},
            ],
            'afternoon': [
                {'food': 'Chicken Sandwich', 'calories': 300, 'protein': 25, 'carbs': 30, 'fat': 12, 'price': 80},
                {'food': 'French Fries', 'calories': 220, 'protein': 3, 'carbs': 29, 'fat': 11, 'price': 45},
                {'food': 'Pizza Slice', 'calories': 250, 'protein': 12, 'carbs': 30, 'fat': 10, 'price': 60},
                {'food': 'Pasta', 'calories': 200, 'protein': 7, 'carbs': 40, 'fat': 2, 'price': 50},
                {'food': 'Rice Bowl', 'calories': 180, 'protein': 4, 'carbs': 36, 'fat': 2, 'price': 35},
                {'food': 'Burger', 'calories': 350, 'protein': 20, 'carbs': 35, 'fat': 18, 'price': 90},
            ],
            'dinner': [
                {'food': 'Steak', 'calories': 280, 'protein': 26, 'carbs': 0, 'fat': 19, 'price': 120},
                {'food': 'Mashed Potatoes', 'calories': 160, 'protein': 3, 'carbs': 24, 'fat': 6, 'price': 30},
                {'food': 'Ice Cream', 'calories': 200, 'protein': 4, 'carbs': 24, 'fat': 10, 'price': 50},
                {'food': 'Chocolate Cake', 'calories': 300, 'protein': 4, 'carbs': 45, 'fat': 12, 'price': 70},
                {'food': 'Fried Chicken', 'calories': 320, 'protein': 24, 'carbs': 8, 'fat': 22, 'price': 85},
            ]
        }
    }
    
    # Create training dataset
    training_data = []
    user_id = 1
    
    for condition, meals in condition_foods.items():
        for meal_type, foods in meals.items():
            for food_data in foods:
                # Create multiple training samples for each food
                for i in range(3):
                    training_data.append({
                        'user_id': user_id,
                        'age': 30 + i*10,
                        'bmi': 22 + i*2,
                        'condition': condition,
                        'budget': 200 + i*100,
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
    df.to_csv('training_dataset_distinct.csv', index=False)
    
    print(f"Created distinct dataset with {len(df)} rows")
    print(f"Unique foods: {df['food'].nunique()}")
    
    # Show food counts by condition
    print("\nFood distribution by condition:")
    for condition in condition_foods.keys():
        condition_foods_count = df[df['condition'] == condition]['food'].nunique()
        print(f"  {condition}: {condition_foods_count} unique foods")
        sample_foods = df[df['condition'] == condition]['food'].unique()[:3]
        print(f"    Sample: {list(sample_foods)}")
    
    return df

if __name__ == "__main__":
    print("=== CREATING DISTINCT MEDICAL DATASET ===\n")
    create_distinct_medical_dataset()
    print("\nDistinct dataset created successfully!")