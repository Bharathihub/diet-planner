#!/usr/bin/env python3

import sqlite3
from datetime import datetime, timedelta

def create_varied_consumption():
    """Create varied consumption data to demonstrate the graph working properly"""
    
    conn = sqlite3.connect('diet_planner.db')
    cur = conn.cursor()
    
    print("=== CREATING VARIED CONSUMPTION DATA ===")
    
    # Clear existing consumption for user 50 this week
    today_date = datetime.now()
    days_since_sunday = today_date.weekday() + 1 if today_date.weekday() != 6 else 0
    week_start = today_date - timedelta(days=days_since_sunday)
    week_end = week_start + timedelta(days=6)
    
    cur.execute("""
        DELETE FROM consumption_log 
        WHERE user_id=50 AND date >= ? AND date <= ? AND meal_type != 'water'
    """, (week_start.strftime("%Y-%m-%d"), week_end.strftime("%Y-%m-%d")))
    
    print("Cleared existing consumption data")
    
    # Create varied consumption patterns
    consumption_patterns = [
        # Sunday: 3/3 meals (100%)
        ("2025-12-21", "breakfast", 105, 1.3, 27, 0.3),
        ("2025-12-21", "lunch", 150, 8, 20, 4),
        ("2025-12-21", "dinner", 200, 15, 10, 8),
        
        # Monday: 2/3 meals (67%)
        ("2025-12-22", "breakfast", 105, 1.3, 27, 0.3),
        ("2025-12-22", "lunch", 150, 8, 20, 4),
        
        # Tuesday: 1/3 meals (33%)
        ("2025-12-23", "breakfast", 105, 1.3, 27, 0.3),
        
        # Wednesday: 3/3 meals (100%)
        ("2025-12-24", "breakfast", 105, 1.3, 27, 0.3),
        ("2025-12-24", "lunch", 150, 8, 20, 4),
        ("2025-12-24", "dinner", 200, 15, 10, 8),
        
        # Thursday: 0/3 meals (0%) - no entries
        
        # Friday: 2/3 meals (67%)
        ("2025-12-26", "breakfast", 105, 1.3, 27, 0.3),
        ("2025-12-26", "dinner", 200, 15, 10, 8),
        
        # Saturday: 3/3 meals (100%)
        ("2025-12-27", "breakfast", 105, 1.3, 27, 0.3),
        ("2025-12-27", "lunch", 150, 8, 20, 4),
        ("2025-12-27", "dinner", 200, 15, 10, 8),
    ]
    
    # Insert varied consumption data
    for date, meal_type, calories, protein, carbs, fat in consumption_patterns:
        cur.execute("""
            INSERT INTO consumption_log (user_id, date, meal_type, calories, protein, carbs, fat)
            VALUES (50, ?, ?, ?, ?, ?, ?)
        """, (date, meal_type, calories, protein, carbs, fat))
        print(f"Added: {date} {meal_type}")
    
    conn.commit()
    
    # Verify the new pattern
    print("\n=== VERIFICATION ===")
    cur.execute("""
        SELECT date, COUNT(*) as meals_consumed
        FROM consumption_log 
        WHERE user_id=50 AND date >= ? AND date <= ? AND meal_type != 'water'
        GROUP BY date
        ORDER BY date
    """, (week_start.strftime("%Y-%m-%d"), week_end.strftime("%Y-%m-%d")))
    
    daily_counts = cur.fetchall()
    
    # Create a complete week view
    days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    for i in range(7):
        date = (week_start + timedelta(days=i)).strftime("%Y-%m-%d")
        day_name = days[i]
        
        # Find meals for this date
        meals_consumed = 0
        for date_data, count in daily_counts:
            if date_data == date:
                meals_consumed = count
                break
        
        percentage = (meals_consumed / 3) * 100
        print(f"{day_name} ({date}): {meals_consumed}/3 meals = {percentage:.1f}%")
    
    conn.close()
    print("\nVaried consumption data created successfully!")

if __name__ == "__main__":
    create_varied_consumption()