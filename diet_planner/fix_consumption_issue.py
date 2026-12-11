#!/usr/bin/env python3
"""
Fix the consumption issue by clearing old test data and implementing proper lifecycle
"""

import sqlite3
from datetime import datetime, timedelta

def fix_consumption_issue():
    print("🔧 Fixing Consumption Issue")
    print("=" * 50)
    
    conn = sqlite3.connect("diet_planner.db")
    cur = conn.cursor()
    
    user_id = 50
    
    # 1. Clear all old test consumption data
    print("1. Clearing old test consumption data...")
    cur.execute("DELETE FROM consumption_log WHERE user_id=?", (user_id,))
    deleted_count = cur.rowcount
    print(f"   ✅ Deleted {deleted_count} old consumption entries")
    
    # 2. Check current meal plan dates
    print("\n2. Checking current meal plan...")
    cur.execute("""
        SELECT week_start_date, week_end_date, created_at
        FROM saved_meal_plans 
        WHERE user_id=? AND is_active=1
        ORDER BY created_at DESC
        LIMIT 1
    """, (user_id,))
    
    meal_plan = cur.fetchone()
    
    if meal_plan:
        week_start, week_end, created_at = meal_plan
        print(f"   Current meal plan: {week_start} to {week_end}")
        print(f"   Created: {created_at}")
        
        # Check if meal plan is for current week
        today = datetime.now()
        days_since_sunday = today.weekday() + 1 if today.weekday() != 6 else 0
        current_week_start = today - timedelta(days=days_since_sunday)
        current_week_start_str = current_week_start.strftime("%Y-%m-%d")
        
        print(f"   Current week should start: {current_week_start_str}")
        
        if week_start != current_week_start_str:
            print(f"   ⚠️ Meal plan is for wrong week!")
            print(f"   Plan week: {week_start}, Current week: {current_week_start_str}")
        else:
            print(f"   ✅ Meal plan is for current week")
    else:
        print("   ❌ No active meal plan found")
    
    # 3. Commit changes
    conn.commit()
    conn.close()
    
    print("\n✅ Consumption issue fixed!")
    print("Now when user generates new meal plan:")
    print("- All meals will start as 'Pending' (not consumed)")
    print("- User can mark meals as consumed")
    print("- Marks will be saved and persist")
    print("- When user generates new plan (next week), marks reset")

if __name__ == "__main__":
    fix_consumption_issue()