#!/usr/bin/env python3

import pandas as pd
import csv

def create_medically_accurate_food_safety():
    """
    Create medically accurate food safety mappings based on medical guidelines
    """
    
    # Medical guidelines for food safety by condition
    food_safety_rules = {
        # DIABETES - Low glycemic index, high fiber, controlled carbs
        'diabetes': {
            'safe': [
                # Low GI fruits
                'Blueberries', 'Guava', 'Orange', 'Kiwi', 'Apple', 'Papaya',
                # Vegetables (all generally safe)
                'Broccoli', 'Cabbage', 'Beans', 'Peas', 'Spinach', 'Carrot', 'Cucumber',
                # Lean proteins
                'Chicken Breast', 'Fish (Salmon)', 'Tofu', 'Egg', 'Prawns', 'Turkey',
                # Complex carbs
                'Brown Rice', 'Oats', 'Dal (Lentils)', 'Quinoa',
                # Nuts (portion controlled)
                'Almonds', 'Walnuts',
                # Others
                'Green Tea', 'Lemon Water', 'Buttermilk'
            ],
            'avoid': [
                # High GI fruits
                'Mango', 'Banana', 'Watermelon',
                # Refined carbs
                'White Rice', 'Dosa', 'Idli', 'Upma', 'Poha',
                # High fat/processed
                'Paneer Curry', 'Fried foods'
            ]
        },
        
        # HYPERTENSION - Low sodium, high potassium, heart-healthy
        'hypertension': {
            'safe': [
                # High potassium fruits
                'Banana', 'Orange', 'Watermelon', 'Guava', 'Papaya', 'Kiwi',
                # Vegetables (especially leafy greens)
                'Spinach', 'Broccoli', 'Beans', 'Peas', 'Carrot', 'Cucumber',
                # Lean proteins (low sodium preparation)
                'Fish (Salmon)', 'Chicken Breast', 'Tofu', 'Egg',
                # Whole grains
                'Brown Rice', 'Oats', 'Quinoa',
                # Others
                'Green Tea', 'Lemon Water', 'Buttermilk'
            ],
            'avoid': [
                # High sodium foods
                'Processed foods', 'Canned foods', 'Pickles',
                # High fat
                'Nuts (in excess)', 'Paneer Curry',
                # Refined foods
                'White Rice', 'Refined flour items'
            ]
        },
        
        # HEART DISEASE - Low saturated fat, omega-3 rich, fiber-rich
        'heart': {
            'safe': [
                # Heart-healthy fruits
                'Blueberries', 'Orange', 'Apple', 'Guava', 'Papaya',
                # Vegetables (antioxidant rich)
                'Broccoli', 'Spinach', 'Beans', 'Peas', 'Carrot',
                # Omega-3 rich proteins
                'Fish (Salmon)', 'Walnuts', 'Tofu',
                # Lean proteins
                'Chicken Breast', 'Turkey', 'Egg whites',
                # Fiber-rich grains
                'Oats', 'Brown Rice', 'Quinoa',
                # Others
                'Green Tea', 'Lemon Water'
            ],
            'avoid': [
                # High saturated fat
                'Paneer Curry', 'Full-fat dairy',
                # High cholesterol
                'Egg yolks (limit)', 'Prawns (limit)',
                # Refined carbs
                'White Rice', 'Refined flour'
            ]
        },
        
        # OBESITY - Low calorie, high fiber, protein-rich
        'obesity': {
            'safe': [
                # Low calorie fruits
                'Watermelon', 'Guava', 'Orange', 'Apple', 'Papaya',
                # High fiber vegetables
                'Broccoli', 'Cabbage', 'Spinach', 'Beans', 'Cucumber',
                # Lean proteins
                'Chicken Breast', 'Fish (Salmon)', 'Tofu', 'Egg whites',
                # Complex carbs (portion controlled)
                'Brown Rice', 'Oats', 'Quinoa',
                # Others
                'Green Tea', 'Lemon Water', 'Buttermilk'
            ],
            'avoid': [
                # High calorie fruits
                'Mango', 'Banana (limit)',
                # High calorie foods
                'Nuts (limit)', 'Paneer Curry',
                # Refined carbs
                'White Rice', 'Dosa', 'Idli'
            ]
        },
        
        # BP (Blood Pressure) - Similar to hypertension
        'bp': {
            'safe': [
                'Banana', 'Orange', 'Watermelon', 'Guava', 'Papaya',
                'Spinach', 'Broccoli', 'Beans', 'Carrot',
                'Fish (Salmon)', 'Chicken Breast', 'Tofu',
                'Brown Rice', 'Oats', 'Green Tea', 'Lemon Water'
            ],
            'avoid': [
                'High sodium foods', 'Processed foods', 'Excess nuts'
            ]
        }
    }
    
    return food_safety_rules

def update_dataset_with_medical_accuracy():
    """
    Update the training dataset with medically accurate food safety information
    """
    
    # Load current dataset
    df = pd.read_csv('training_dataset.csv')
    
    # Get medical rules
    safety_rules = create_medically_accurate_food_safety()
    
    print("Current dataset shape:", df.shape)
    print("Unique foods:", df['food'].nunique())
    print("Conditions in dataset:", df['safe_for'].value_counts().head())
    
    # Analyze current problematic assignments
    problematic_foods = []
    
    for _, row in df.iterrows():
        food = row['food']
        safe_for = str(row['safe_for']).lower()
        
        # Check each condition
        for condition in ['diabetes', 'hypertension', 'heart', 'obesity', 'bp']:
            if condition in safe_for:
                if condition in safety_rules:
                    # Check if this food should be avoided for this condition
                    avoid_foods = [f.lower() for f in safety_rules[condition].get('avoid', [])]
                    if any(avoid_food in food.lower() for avoid_food in avoid_foods):
                        problematic_foods.append({
                            'food': food,
                            'condition': condition,
                            'issue': 'Should be avoided'
                        })
    
    print(f"\nFound {len(problematic_foods)} problematic food-condition assignments:")
    for item in problematic_foods[:10]:  # Show first 10
        print(f"  - {item['food']} marked safe for {item['condition']} ({item['issue']})")
    
    return problematic_foods

if __name__ == "__main__":
    print("=== MEDICAL FOOD SAFETY ANALYSIS ===\n")
    
    # Analyze current dataset
    problematic = update_dataset_with_medical_accuracy()
    
    print(f"\n=== RECOMMENDATIONS ===")
    print("1. Remove high-GI fruits (Mango, Banana) from diabetes-safe foods")
    print("2. Limit high-sodium foods for hypertension/BP conditions") 
    print("3. Reduce high-calorie foods for obesity condition")
    print("4. Limit high-cholesterol foods for heart condition")
    print("5. Add more condition-specific foods to increase variety")
    
    print(f"\nTotal issues found: {len(problematic)}")