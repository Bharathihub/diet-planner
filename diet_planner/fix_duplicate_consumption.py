#!/usr/bin/env python3

import sqlite3
from datetime import datetime, timedelta

def fix_duplicate_consumption():
    """Remove duplicate consumption entries and keep only one per meal per day"""
    
    conn = sqlite3.connect('diet_planner.db')
    cur = conn.cursor()
    
    print("=== FIXING DUPLICATE CONSUMPTION ENTRIES ===")
    
    # Get current week dates
    today_date = datetime.now()
    days_since_sunday = today_date.weekday() + 1 if today_date.weekday() != 6 else 0
    week_start = today_date - timedelta(days=days_since_sunday)
    week_end = week_start + timedelta(days=6)
    
    # Get all consumption entries for user 50 this week
    cur.execute("""
        SELECT id, user_id, date, meal_type, calories, protein, carbs, fat
        FROM consumption_log 
        WHERE user_id=50 AND date >= ? AND date <= ? AND meal_type != 'water'
        ORDER BY date, meal_type, id
    """, (week_start.strftime("%Y-%m-%d"), week_end.strftime("%Y-%m-%d")))
    
    all_entries = cur.fetchall()
    
    # Group by date and meal_type, keep only the first entry for each
    seen_combinations = set()
    entries_to_delete = []
    
    for entry in all_entries:
        entry_id, user_id, date, meal_type, calories, protein, carbs, fat = entry
        combination_key = (date, meal_type)
        
        if combination_key in seen_combinations:
            # This is a duplicate, mark for deletion
            entries_to_delete.append(entry_id)
            print(f"Marking for deletion: {date} {meal_type} (ID: {entry_id})")
        else:
            # First occurrence, keep it
            seen_combinations.add(combination_key)
            print(f"Keeping: {date} {meal_type} (ID: {entry_id})")
    
    # Delete duplicate entries
    if entries_to_delete:
        print(f"\nDeleting {len(entries_to_delete)} duplicate entries...")
        for entry_id in entries_to_delete:
            cur.execute("DELETE FROM consumption_log WHERE id=?", (entry_id,))
        
        conn.commit()
        print("Duplicates removed successfully!")
    else:
        print("No duplicates found to remove.")
    
    # Verify the fix
    print("\n=== VERIFICATION ===")
    cur.execute("""
        SELECT date, meal_type, COUNT(*) as count
        FROM consumption_log 
        WHERE user_id=50 AND date >= ? AND date <= ? AND meal_type != 'water'
        GROUP BY date, meal_type
        ORDER BY date, meal_type
    """, (week_start.strftime("%Y-%m-%d"), week_end.strftime("%Y-%m-%d")))
    
    verification = cur.fetchall()
    print("After cleanup:")
    for date, meal_type, count in verification:
        print(f"  {date} {meal_type}: {count} entries")
    
    conn.close()

if __name__ == "__main__":
    fix_duplicate_consumption()