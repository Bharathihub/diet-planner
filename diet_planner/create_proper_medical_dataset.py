#!/usr/bin/env python3
"""
Create a proper medical dataset with realistic food structure:
- Breakfast: Fruits, sandwiches, drinks, complex carbs, protein, healthy fats
- Lunch: Steamed vegetables, curry, grilled items, lean proteins, whole grains
- Dinner: Lean proteins, whole grains, colorful vegetables for recovery and sleep

All foods are medically appropriate for each condition.
"""

import pandas as pd

def create_proper_medical_dataset():
    """Create medically accurate dataset for all health conditions"""
    
    # Comprehensive food database with proper meal timing
    foods_data = []
    
    # =============================================================================
    # BREAKFAST FOODS: Complex carbs + Protein + Healthy fats + Fruits + Drinks
    # =============================================================================
    
    breakfast_foods = {
        # Fruits (All conditions - natural, nutritious)
        'Apple': {'calories': 95, 'protein': 0.5, 'carbs': 25, 'fat': 0.3, 'price': 20, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Banana': {'calories': 105, 'protein': 1.3, 'carbs': 27, 'fat': 0.4, 'price': 15, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Orange': {'calories': 62, 'protein': 1.2, 'carbs': 15, 'fat': 0.2, 'price': 18, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Papaya': {'calories': 60, 'protein': 0.6, 'carbs': 15, 'fat': 0.1, 'price': 25, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Watermelon': {'calories': 46, 'protein': 0.9, 'carbs': 12, 'fat': 0.2, 'price': 20, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Pomegranate': {'calories': 83, 'protein': 1.7, 'carbs': 19, 'fat': 1.2, 'price': 60, 'safe_for': 'diabetes,bp,heart,normal'},
        
        # Complex Carbohydrates
        'Oats': {'calories': 150, 'protein': 5, 'carbs': 27, 'fat': 3, 'price': 30, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Whole Wheat Bread': {'calories': 80, 'protein': 4, 'carbs': 14, 'fat': 1, 'price': 25, 'safe_for': 'diabetes,bp,heart,normal'},
        'Brown Bread': {'calories': 120, 'protein': 4, 'carbs': 22, 'fat': 2, 'price': 25, 'safe_for': 'diabetes,bp,heart,normal'},
        'Upma': {'calories': 180, 'protein': 4, 'carbs': 30, 'fat': 5, 'price': 20, 'safe_for': 'diabetes,bp,heart,normal'},
        'Poha': {'calories': 160, 'protein': 3, 'carbs': 32, 'fat': 2, 'price': 18, 'safe_for': 'diabetes,bp,heart,normal'},
        'Idli': {'calories': 58, 'protein': 2, 'carbs': 12, 'fat': 0.5, 'price': 15, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        
        # Proteins
        'Boiled Egg': {'calories': 70, 'protein': 6, 'carbs': 1, 'fat': 5, 'price': 8, 'safe_for': 'diabetes,bp,heart,normal'},
        'Egg White': {'calories': 17, 'protein': 4, 'carbs': 0, 'fat': 0, 'price': 5, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Greek Yogurt': {'calories': 100, 'protein': 10, 'carbs': 6, 'fat': 0, 'price': 40, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Paneer': {'calories': 265, 'protein': 18, 'carbs': 4, 'fat': 20, 'price': 80, 'safe_for': 'diabetes,bp,heart,normal'},
        
        # Healthy Fats & Nuts
        'Almonds (10 pieces)': {'calories': 70, 'protein': 3, 'carbs': 3, 'fat': 6, 'price': 50, 'safe_for': 'diabetes,bp,heart,normal'},
        'Walnuts (5 pieces)': {'calories': 65, 'protein': 1.5, 'carbs': 1, 'fat': 6.5, 'price': 60, 'safe_for': 'diabetes,bp,heart,normal'},
        
        # Sandwiches & Combinations
        'Vegetable Sandwich': {'calories': 200, 'protein': 8, 'carbs': 30, 'fat': 6, 'price': 40, 'safe_for': 'diabetes,bp,heart,normal'},
        'Egg Sandwich': {'calories': 250, 'protein': 12, 'carbs': 25, 'fat': 12, 'price': 35, 'safe_for': 'diabetes,bp,heart,normal'},
        'Paneer Sandwich': {'calories': 280, 'protein': 15, 'carbs': 28, 'fat': 14, 'price': 50, 'safe_for': 'diabetes,bp,heart,normal'},
        
        # Healthy Drinks
        'Green Tea': {'calories': 2, 'protein': 0, 'carbs': 0, 'fat': 0, 'price': 10, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Lemon Water': {'calories': 7, 'protein': 0, 'carbs': 2, 'fat': 0, 'price': 5, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Buttermilk': {'calories': 40, 'protein': 2, 'carbs': 5, 'fat': 1, 'price': 15, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Fresh Fruit Juice': {'calories': 110, 'protein': 1, 'carbs': 26, 'fat': 0, 'price': 30, 'safe_for': 'bp,heart,normal'},
    }
    
    # =============================================================================
    # LUNCH FOODS: Lean proteins + Whole grains + Steamed vegetables + Curries
    # =============================================================================
    
    lunch_foods = {
        # Steamed Vegetables
        'Steamed Broccoli': {'calories': 55, 'protein': 4, 'carbs': 11, 'fat': 0.6, 'price': 40, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Steamed Cauliflower': {'calories': 25, 'protein': 2, 'carbs': 5, 'fat': 0.3, 'price': 30, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Steamed Carrots': {'calories': 35, 'protein': 0.8, 'carbs': 8, 'fat': 0.2, 'price': 25, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Mixed Steamed Vegetables': {'calories': 80, 'protein': 4, 'carbs': 16, 'fat': 0.5, 'price': 35, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Steamed Spinach': {'calories': 23, 'protein': 3, 'carbs': 4, 'fat': 0.4, 'price': 20, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        
        # Grilled Items
        'Grilled Chicken Breast': {'calories': 165, 'protein': 31, 'carbs': 0, 'fat': 3.6, 'price': 120, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Grilled Fish': {'calories': 140, 'protein': 25, 'carbs': 0, 'fat': 4, 'price': 150, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Grilled Paneer': {'calories': 200, 'protein': 14, 'carbs': 3, 'fat': 15, 'price': 80, 'safe_for': 'diabetes,bp,heart,normal'},
        'Grilled Vegetables': {'calories': 90, 'protein': 3, 'carbs': 18, 'fat': 2, 'price': 40, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        
        # Curries (Healthy versions)
        'Dal (Lentil Curry)': {'calories': 180, 'protein': 12, 'carbs': 30, 'fat': 1, 'price': 25, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Chickpea Curry': {'calories': 210, 'protein': 11, 'carbs': 35, 'fat': 3, 'price': 30, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Vegetable Curry': {'calories': 120, 'protein': 4, 'carbs': 20, 'fat': 3, 'price': 35, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Fish Curry': {'calories': 180, 'protein': 20, 'carbs': 8, 'fat': 8, 'price': 120, 'safe_for': 'diabetes,bp,heart,normal'},
        'Chicken Curry': {'calories': 200, 'protein': 22, 'carbs': 6, 'fat': 10, 'price': 100, 'safe_for': 'diabetes,bp,heart,normal'},
        
        # Whole Grains
        'Brown Rice': {'calories': 220, 'protein': 5, 'carbs': 45, 'fat': 2, 'price': 30, 'safe_for': 'diabetes,bp,heart,normal'},
        'Quinoa': {'calories': 180, 'protein': 8, 'carbs': 32, 'fat': 3, 'price': 80, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Whole Wheat Roti': {'calories': 80, 'protein': 3, 'carbs': 15, 'fat': 1, 'price': 8, 'safe_for': 'diabetes,bp,heart,normal'},
        'Millet': {'calories': 190, 'protein': 6, 'carbs': 38, 'fat': 2, 'price': 40, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        
        # Salads
        'Green Salad': {'calories': 50, 'protein': 3, 'carbs': 10, 'fat': 0.5, 'price': 30, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Cucumber Salad': {'calories': 16, 'protein': 0.7, 'carbs': 4, 'fat': 0.1, 'price': 15, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Beetroot Salad': {'calories': 60, 'protein': 2, 'carbs': 13, 'fat': 0.2, 'price': 25, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
    }
    
    # =============================================================================
    # DINNER FOODS: Lean proteins + Colorful vegetables + Light grains for recovery
    # =============================================================================
    
    dinner_foods = {
        # Lean Proteins for Recovery
        'Grilled Salmon': {'calories': 180, 'protein': 25, 'carbs': 0, 'fat': 8, 'price': 200, 'safe_for': 'diabetes,bp,heart,normal'},
        'Baked Chicken': {'calories': 150, 'protein': 28, 'carbs': 0, 'fat': 3, 'price': 100, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Steamed Fish': {'calories': 120, 'protein': 22, 'carbs': 0, 'fat': 3, 'price': 120, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Tofu Curry': {'calories': 140, 'protein': 15, 'carbs': 8, 'fat': 6, 'price': 60, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Egg Curry': {'calories': 160, 'protein': 12, 'carbs': 5, 'fat': 10, 'price': 25, 'safe_for': 'diabetes,bp,heart,normal'},
        
        # Colorful Vegetables for Antioxidants
        'Roasted Bell Peppers': {'calories': 40, 'protein': 1, 'carbs': 9, 'fat': 0.3, 'price': 35, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Sautéed Spinach': {'calories': 35, 'protein': 4, 'carbs': 5, 'fat': 0.5, 'price': 20, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Roasted Zucchini': {'calories': 25, 'protein': 2, 'carbs': 5, 'fat': 0.4, 'price': 40, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Steamed Asparagus': {'calories': 40, 'protein': 4, 'carbs': 8, 'fat': 0.2, 'price': 80, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Cabbage Stir-fry': {'calories': 50, 'protein': 2, 'carbs': 11, 'fat': 0.2, 'price': 15, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        
        # Light Grains for Better Sleep
        'Vegetable Khichdi': {'calories': 150, 'protein': 6, 'carbs': 28, 'fat': 2, 'price': 25, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Quinoa Salad': {'calories': 160, 'protein': 6, 'carbs': 30, 'fat': 3, 'price': 70, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Vegetable Soup': {'calories': 80, 'protein': 3, 'carbs': 15, 'fat': 1, 'price': 30, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Clear Chicken Soup': {'calories': 100, 'protein': 8, 'carbs': 8, 'fat': 3, 'price': 50, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        
        # Light Combinations
        'Grilled Vegetables with Herbs': {'calories': 70, 'protein': 3, 'carbs': 14, 'fat': 1, 'price': 40, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
        'Steamed Momos (Vegetable)': {'calories': 120, 'protein': 4, 'carbs': 20, 'fat': 3, 'price': 40, 'safe_for': 'diabetes,bp,heart,normal'},
        'Baked Sweet Potato': {'calories': 100, 'protein': 2, 'carbs': 23, 'fat': 0.1, 'price': 20, 'safe_for': 'diabetes,bp,obesity,heart,normal'},
    }
    
    # Combine all foods with meal timing
    for food_name, details in breakfast_foods.items():
        foods_data.append({
            'food': food_name,
            'meal': 'morning',
            'calories': details['calories'],
            'protein': details['protein'],
            'carbs': details['carbs'],
            'fat': details['fat'],
            'safe_for': details['safe_for'],
            'price': details['price']
        })
    
    for food_name, details in lunch_foods.items():
        foods_data.append({
            'food': food_name,
            'meal': 'afternoon',
            'calories': details['calories'],
            'protein': details['protein'],
            'carbs': details['carbs'],
            'fat': details['fat'],
            'safe_for': details['safe_for'],
            'price': details['price']
        })
    
    for food_name, details in dinner_foods.items():
        foods_data.append({
            'food': food_name,
            'meal': 'dinner',
            'calories': details['calories'],
            'protein': details['protein'],
            'carbs': details['carbs'],
            'fat': details['fat'],
            'safe_for': details['safe_for'],
            'price': details['price']
        })
    
    # Create DataFrame
    df = pd.DataFrame(foods_data)
    
    # Save to CSV
    df.to_csv('training_dataset.csv', index=False)
    
    print("✅ Created proper medical dataset with realistic food structure!")
    print(f"📊 Total foods: {len(df)}")
    print(f"🍳 Breakfast foods: {len(breakfast_foods)}")
    print(f"🍽️ Lunch foods: {len(lunch_foods)}")
    print(f"🌙 Dinner foods: {len(dinner_foods)}")
    
    # Show sample by condition
    conditions = ['diabetes', 'bp', 'obesity', 'heart', 'normal']
    for condition in conditions:
        condition_foods = df[df['safe_for'].str.contains(condition)]
        print(f"\n{condition.upper()} condition: {len(condition_foods)} foods available")
        
        breakfast_count = len(condition_foods[condition_foods['meal'] == 'morning'])
        lunch_count = len(condition_foods[condition_foods['meal'] == 'afternoon'])
        dinner_count = len(condition_foods[condition_foods['meal'] == 'dinner'])
        
        print(f"  Breakfast: {breakfast_count}, Lunch: {lunch_count}, Dinner: {dinner_count}")
    
    return df

if __name__ == "__main__":
    create_proper_medical_dataset()