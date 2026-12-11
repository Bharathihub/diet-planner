import pandas as pd

# Load the dataset
training_df = pd.read_csv("training_dataset.csv")
foods_df = training_df[['food', 'calories', 'protein', 'carbs', 'fat', 'safe_for', 'meal', 'price']].drop_duplicates()

# Normalize column names
foods_df.columns = [c.strip().lower() for c in foods_df.columns]

print(f"Total unique foods in dataset: {len(foods_df)}")
print(f"Foods by meal type:")
print(foods_df['meal'].value_counts())

# Test different conditions
conditions_to_test = ['normal', 'diabetes', 'hypertension', 'heart', 'obesity']

for test_condition in conditions_to_test:
    print(f"\n=== Testing condition: {test_condition} ===")
    
    def safe_for_match(s):
        if pd.isna(s):
            return False
        vals = [x.strip().lower() for x in str(s).split(",")]
        
        if test_condition == "normal":
            return True
        else:
            return test_condition in vals
    
    eligible = foods_df[foods_df["safe_for"].apply(safe_for_match)].copy()
    
    print(f"Total eligible foods: {len(eligible)}")
    
    # Count by meal type
    meal_counts = eligible['meal'].value_counts()
    print("Foods by meal type:")
    for meal, count in meal_counts.items():
        print(f"  {meal}: {count}")
    
    # Show some example foods
    print("Example foods:")
    for meal in ['morning', 'afternoon', 'dinner']:
        meal_foods = eligible[eligible['meal'] == meal]['food'].head(5).tolist()
        print(f"  {meal}: {meal_foods}")