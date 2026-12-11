#!/usr/bin/env python3
"""
Fix BP condition mapping in dataset
Replace 'hypertension' with 'bp' in the safe_for column
"""

import pandas as pd

def fix_bp_condition():
    """Fix BP condition mapping in training dataset"""
    
    # Load the dataset
    df = pd.read_csv("training_dataset.csv")
    
    print(f"Original dataset shape: {df.shape}")
    print(f"Original unique safe_for values: {df['safe_for'].unique()}")
    
    # Count foods with hypertension before fix
    hypertension_count = df[df['safe_for'] == 'hypertension'].shape[0]
    print(f"Foods with 'hypertension' condition: {hypertension_count}")
    
    # Replace 'hypertension' with 'bp' in safe_for column
    df['safe_for'] = df['safe_for'].replace('hypertension', 'bp')
    
    # Count foods with bp after fix
    bp_count = df[df['safe_for'] == 'bp'].shape[0]
    print(f"Foods with 'bp' condition after fix: {bp_count}")
    
    print(f"Updated unique safe_for values: {df['safe_for'].unique()}")
    
    # Save the updated dataset
    df.to_csv("training_dataset.csv", index=False)
    print("✅ Dataset updated successfully!")
    
    # Verify the fix by checking some BP foods
    bp_foods = df[df['safe_for'] == 'bp']
    print(f"\nSample BP foods:")
    print(bp_foods[['food', 'safe_for', 'meal']].head(10))
    
    # Check foods by meal type
    bp_morning = bp_foods[bp_foods['meal'] == 'morning']['food'].unique()
    bp_afternoon = bp_foods[bp_foods['meal'] == 'afternoon']['food'].unique()
    bp_dinner = bp_foods[bp_foods['meal'] == 'dinner']['food'].unique()
    
    print(f"\nBP foods by meal:")
    print(f"Morning: {len(bp_morning)} foods - {list(bp_morning)[:5]}...")
    print(f"Afternoon: {len(bp_afternoon)} foods - {list(bp_afternoon)[:5]}...")
    print(f"Dinner: {len(bp_dinner)} foods - {list(bp_dinner)[:5]}...")

if __name__ == "__main__":
    fix_bp_condition()