"""
Test script to simulate the new weekly plan logic
"""

def simulate_weekly_plan_generation():
    """Simulate the frontend weekly plan generation logic"""
    
    # Mock data - simulate what frontend would have
    selected_foods = {
        'breakfast': [
            {'food': 'Oats', 'calories': 150, 'protein': 5, 'fat': 3, 'carbs': 27},
            {'food': 'Apple', 'calories': 95, 'protein': 0.5, 'fat': 0.3, 'carbs': 25}
        ],
        'lunch': [
            {'food': 'Brown Rice', 'calories': 220, 'protein': 5, 'fat': 2, 'carbs': 45}
        ],
        'dinner': [
            {'food': 'Chicken Breast', 'calories': 250, 'protein': 30, 'fat': 10, 'carbs': 0}
        ]
    }
    
    # Mock all available foods
    all_foods = {
        'morning': [
            {'food': 'Oats', 'calories': 150, 'protein': 5, 'fat': 3, 'carbs': 27},
            {'food': 'Apple', 'calories': 95, 'protein': 0.5, 'fat': 0.3, 'carbs': 25},
            {'food': 'Banana', 'calories': 105, 'protein': 1.3, 'fat': 0.3, 'carbs': 27},
            {'food': 'Eggs', 'calories': 78, 'protein': 6, 'fat': 5, 'carbs': 0.6},
            {'food': 'Greek Yogurt', 'calories': 100, 'protein': 10, 'fat': 0.4, 'carbs': 6}
        ],
        'afternoon': [
            {'food': 'Brown Rice', 'calories': 220, 'protein': 5, 'fat': 2, 'carbs': 45},
            {'food': 'Dal', 'calories': 180, 'protein': 10, 'fat': 6, 'carbs': 25},
            {'food': 'Quinoa Salad', 'calories': 180, 'protein': 8, 'fat': 3, 'carbs': 32},
            {'food': 'Vegetable Curry', 'calories': 160, 'protein': 6, 'fat': 7, 'carbs': 20}
        ],
        'dinner': [
            {'food': 'Chicken Breast', 'calories': 250, 'protein': 30, 'fat': 10, 'carbs': 0},
            {'food': 'Fish Salmon', 'calories': 200, 'protein': 22, 'fat': 12, 'carbs': 0},
            {'food': 'Tofu', 'calories': 150, 'protein': 15, 'fat': 8, 'carbs': 5},
            {'food': 'Vegetable Soup', 'calories': 150, 'protein': 5, 'fat': 4, 'carbs': 20}
        ]
    }
    
    def create_meal_pool(meal_type):
        """Create food pool with 50% selected + 50% unselected"""
        meal_key = 'morning' if meal_type == 'breakfast' else 'afternoon' if meal_type == 'lunch' else 'dinner'
        
        selected = selected_foods.get(meal_type, [])
        all_available = all_foods.get(meal_key, [])
        
        # Get unselected foods
        unselected = [food for food in all_available 
                     if not any(sel_food['food'] == food['food'] for sel_food in selected)]
        
        # Mix: 50% selected + 50% unselected
        pool = []
        target_size = max(7, len(selected) + len(unselected))
        
        # Add selected foods (prioritized)
        for i in range(int(target_size * 0.5)):
            if selected:
                pool.append(selected[i % len(selected)])
        
        # Add unselected foods for variety
        for i in range(int(target_size * 0.5)):
            if unselected:
                pool.append(unselected[i % len(unselected)])
        
        return pool, selected, unselected
    
    print("=== WEEKLY PLAN GENERATION TEST ===\n")
    
    # Test each meal type
    for meal_type in ['breakfast', 'lunch', 'dinner']:
        pool, selected, unselected = create_meal_pool(meal_type)
        
        print(f"{meal_type.upper()}:")
        print(f"  Selected by user: {len(selected)} foods")
        for food in selected:
            print(f"    ✓ {food['food']}")
        
        print(f"  Available unselected: {len(unselected)} foods")
        for food in unselected[:3]:
            print(f"    • {food['food']}")
        if len(unselected) > 3:
            print(f"    ... and {len(unselected) - 3} more")
        
        print(f"  Final pool size: {len(pool)} foods")
        print(f"  Mix: ~{len([f for f in pool if any(s['food'] == f['food'] for s in selected)])} selected + ~{len([f for f in pool if not any(s['food'] == f['food'] for s in selected)])} unselected")
        print()
    
    # Generate sample week
    days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    
    print("=== SAMPLE WEEKLY PLAN ===")
    
    breakfast_pool, _, _ = create_meal_pool('breakfast')
    lunch_pool, _, _ = create_meal_pool('lunch')
    dinner_pool, _, _ = create_meal_pool('dinner')
    
    for day_idx, day in enumerate(days):
        print(f"\n{day}:")
        
        # Simulate variety selection
        breakfast_food = breakfast_pool[day_idx % len(breakfast_pool)] if breakfast_pool else None
        lunch_food = lunch_pool[day_idx % len(lunch_pool)] if lunch_pool else None
        dinner_food = dinner_pool[day_idx % len(dinner_pool)] if dinner_pool else None
        
        # Check if selected by user
        breakfast_selected = any(s['food'] == breakfast_food['food'] for s in selected_foods.get('breakfast', [])) if breakfast_food else False
        lunch_selected = any(s['food'] == lunch_food['food'] for s in selected_foods.get('lunch', [])) if lunch_food else False
        dinner_selected = any(s['food'] == dinner_food['food'] for s in selected_foods.get('dinner', [])) if dinner_food else False
        
        if breakfast_food:
            status = "✓ Your Choice" if breakfast_selected else "★ Recommended"
            print(f"  Breakfast: {breakfast_food['food']} ({status})")
        
        if lunch_food:
            status = "✓ Your Choice" if lunch_selected else "★ Recommended"
            print(f"  Lunch: {lunch_food['food']} ({status})")
        
        if dinner_food:
            status = "✓ Your Choice" if dinner_selected else "★ Recommended"
            print(f"  Dinner: {dinner_food['food']} ({status})")

if __name__ == "__main__":
    simulate_weekly_plan_generation()