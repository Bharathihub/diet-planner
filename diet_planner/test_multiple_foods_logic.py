"""
Test the new multiple foods per meal logic
"""

def simulate_multiple_foods_weekly_plan():
    """Simulate the new weekly plan with 2-3 foods per meal"""
    
    # Mock selected foods
    selected_foods = {
        'breakfast': [
            {'food': 'Oats', 'calories': 150, 'protein': 5},
            {'food': 'Apple', 'calories': 95, 'protein': 0.5}
        ],
        'lunch': [
            {'food': 'Brown Rice', 'calories': 220, 'protein': 5}
        ],
        'dinner': [
            {'food': 'Chicken Breast', 'calories': 250, 'protein': 30}
        ]
    }
    
    # Mock all available foods
    all_foods = {
        'morning': [
            {'food': 'Oats', 'calories': 150, 'protein': 5},
            {'food': 'Apple', 'calories': 95, 'protein': 0.5},
            {'food': 'Banana', 'calories': 105, 'protein': 1.3},
            {'food': 'Eggs', 'calories': 78, 'protein': 6},
            {'food': 'Greek Yogurt', 'calories': 100, 'protein': 10},
            {'food': 'Almonds', 'calories': 160, 'protein': 6}
        ],
        'afternoon': [
            {'food': 'Brown Rice', 'calories': 220, 'protein': 5},
            {'food': 'Dal', 'calories': 180, 'protein': 10},
            {'food': 'Quinoa Salad', 'calories': 180, 'protein': 8},
            {'food': 'Vegetable Curry', 'calories': 160, 'protein': 6},
            {'food': 'Chickpea Salad', 'calories': 170, 'protein': 8}
        ],
        'dinner': [
            {'food': 'Chicken Breast', 'calories': 250, 'protein': 30},
            {'food': 'Fish Salmon', 'calories': 200, 'protein': 22},
            {'food': 'Tofu', 'calories': 150, 'protein': 15},
            {'food': 'Vegetable Soup', 'calories': 150, 'protein': 5}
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
        
        return pool
    
    def select_multiple_foods(pool, count=2):
        """Select multiple foods ensuring variety"""
        if not pool or len(pool) == 0:
            return []
        
        selected_foods_list = []
        available_pool = pool.copy()
        used_foods = set()
        
        for i in range(min(count, len(available_pool))):
            # Filter out already used foods
            available = [f for f in available_pool if f['food'] not in used_foods]
            if not available:
                break
                
            # Select with some variety
            selected_food = available[i % len(available)]
            selected_foods_list.append(selected_food)
            used_foods.add(selected_food['food'])
        
        return selected_foods_list
    
    print("=== MULTIPLE FOODS WEEKLY PLAN TEST ===\n")
    
    # Create pools
    breakfast_pool = create_meal_pool('breakfast')
    lunch_pool = create_meal_pool('lunch')
    dinner_pool = create_meal_pool('dinner')
    
    print("Food Pools Created:")
    print(f"  Breakfast pool: {len(breakfast_pool)} foods")
    print(f"  Lunch pool: {len(lunch_pool)} foods")
    print(f"  Dinner pool: {len(dinner_pool)} foods")
    
    # Generate sample days
    days = ['Sunday', 'Monday', 'Tuesday']
    
    print(f"\n=== SAMPLE DAYS (2-3 foods per meal) ===")
    
    for day_idx, day in enumerate(days):
        print(f"\n{day}:")
        
        # Select multiple foods per meal
        breakfast_foods = select_multiple_foods(breakfast_pool, 2)
        lunch_foods = select_multiple_foods(lunch_pool, 3)
        dinner_foods = select_multiple_foods(dinner_pool, 2)
        
        print("  Breakfast:")
        for food in breakfast_foods:
            is_selected = any(s['food'] == food['food'] for s in selected_foods.get('breakfast', []))
            symbol = "✓" if is_selected else "★"
            status = "Your Choice" if is_selected else "Recommended"
            print(f"    {symbol} {food['food']} - {food['calories']} kcal ({status})")
        
        print("  Lunch:")
        for food in lunch_foods:
            is_selected = any(s['food'] == food['food'] for s in selected_foods.get('lunch', []))
            symbol = "✓" if is_selected else "★"
            status = "Your Choice" if is_selected else "Recommended"
            print(f"    {symbol} {food['food']} - {food['calories']} kcal ({status})")
        
        print("  Dinner:")
        for food in dinner_foods:
            is_selected = any(s['food'] == food['food'] for s in selected_foods.get('dinner', []))
            symbol = "✓" if is_selected else "★"
            status = "Your Choice" if is_selected else "Recommended"
            print(f"    {symbol} {food['food']} - {food['calories']} kcal ({status})")

if __name__ == "__main__":
    simulate_multiple_foods_weekly_plan()