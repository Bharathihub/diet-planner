#!/usr/bin/env python3
"""
Check foods available for each health condition
"""

import pandas as pd

def check_foods():
    """Check foods by condition"""
    
    print("🍽️ Checking foods by health condition...")
    
    try:
        df = pd.read_csv("training_dataset.csv")
        
        conditions = ['normal', 'diabetes', 'hypertension', 'heart', 'obesity', 'bp']
        
        for cond in conditions:
            foods = df[df['safe_for'].str.contains(cond, na=False, case=False)]['food'].unique()
            print(f"\n{cond.upper()}: {len(foods)} foods")
            
            if len(foods) == 0:
                print(f"  ❌ NO FOODS FOUND for {cond}")
            elif len(foods) < 15:
                print(f"  ⚠️  Limited foods: {list(foods)}")
            else:
                print(f"  ✅ Good coverage: {list(foods)[:5]}... (+{len(foods)-5} more)")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    check_foods()