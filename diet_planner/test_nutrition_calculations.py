"""
Test nutrition calculations for the donut chart
"""

def test_nutrition_calculations():
    """Test that nutrition percentages are calculated correctly"""
    
    # Sample meal data
    breakfast_foods = [
        {'food': 'Oats', 'calories': 150, 'protein': 5, 'fat': 3, 'carbs': 27},
        {'food': 'Banana', 'calories': 105, 'protein': 1.3, 'fat': 0.3, 'carbs': 27},
        {'food': 'Eggs', 'calories': 78, 'protein': 6, 'fat': 5, 'carbs': 0.6}
    ]
    
    lunch_foods = [
        {'food': 'Brown Rice', 'calories': 220, 'protein': 5, 'fat': 2, 'carbs': 45},
        {'food': 'Dal', 'calories': 180, 'protein': 10, 'fat': 6, 'carbs': 25},
        {'food': 'Salad', 'calories': 120, 'protein': 3, 'fat': 5, 'carbs': 10}
    ]
    
    dinner_foods = [
        {'food': 'Chicken Breast', 'calories': 250, 'protein': 30, 'fat': 10, 'carbs': 0},
        {'food': 'Vegetables', 'calories': 80, 'protein': 3, 'fat': 1, 'carbs': 15},
        {'food': 'Quinoa', 'calories': 170, 'protein': 6, 'fat': 3, 'carbs': 30}
    ]
    
    # Calculate totals
    total_calories = 0
    total_protein = 0
    total_fat = 0
    total_carbs = 0
    
    for meal_foods in [breakfast_foods, lunch_foods, dinner_foods]:
        for food in meal_foods:
            total_calories += food['calories']
            total_protein += food['protein']
            total_fat += food['fat']
            total_carbs += food['carbs']
    
    print("=== NUTRITION TOTALS ===")
    print(f"Total Calories: {total_calories} kcal")
    print(f"Total Protein: {total_protein}g")
    print(f"Total Fat: {total_fat}g")
    print(f"Total Carbs: {total_carbs}g")
    
    # Calculate calories from macros
    protein_cals = total_protein * 4  # 4 cal/g
    fat_cals = total_fat * 9  # 9 cal/g
    carbs_cals = total_carbs * 4  # 4 cal/g
    total_macro_cals = protein_cals + fat_cals + carbs_cals
    
    print(f"\n=== CALORIES FROM MACROS ===")
    print(f"Protein: {protein_cals} kcal ({total_protein}g × 4)")
    print(f"Fat: {fat_cals} kcal ({total_fat}g × 9)")
    print(f"Carbs: {carbs_cals} kcal ({total_carbs}g × 4)")
    print(f"Total from macros: {total_macro_cals} kcal")
    
    # Calculate percentages
    protein_percent = round((protein_cals / total_macro_cals) * 100) if total_macro_cals > 0 else 0
    fat_percent = round((fat_cals / total_macro_cals) * 100) if total_macro_cals > 0 else 0
    carbs_percent = round((carbs_cals / total_macro_cals) * 100) if total_macro_cals > 0 else 0
    
    print(f"\n=== MACRO PERCENTAGES ===")
    print(f"Protein: {protein_percent}%")
    print(f"Carbs: {carbs_percent}%")
    print(f"Fat: {fat_percent}%")
    print(f"Total: {protein_percent + carbs_percent + fat_percent}%")
    
    # Verify percentages add up to ~100%
    total_percent = protein_percent + carbs_percent + fat_percent
    if 99 <= total_percent <= 101:
        print("\n✅ Percentages add up correctly!")
    else:
        print(f"\n⚠️  Percentages don't add up to 100% (got {total_percent}%)")

if __name__ == "__main__":
    test_nutrition_calculations()