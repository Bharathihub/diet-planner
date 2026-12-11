import pandas as pd

# Load the dataset
training_df = pd.read_csv("training_dataset.csv")
foods_df = training_df[['food', 'calories', 'protein', 'carbs', 'fat', 'safe_for', 'meal', 'price']].drop_duplicates()

# Normalize column names
foods_df.columns = [c.strip().lower() for c in foods_df.columns]

print("=== Checking foods for DIABETES condition ===")

def safe_for_match(s, condition="diabetes"):
    if pd.isna(s):
        return False
    vals = [x.strip().lower() for x in str(s).split(",")]
    return condition in vals

# Filter foods safe for diabetes
eligible = foods_df[foods_df["safe_for"].apply(safe_for_match)].copy()

print(f"Total foods safe for diabetes: {len(eligible)}")

# Check by meal type
for meal in ['morning', 'afternoon', 'dinner']:
    meal_foods = eligible[eligible["meal"] == meal]
    unique_foods = meal_foods.drop_duplicates(subset=['food'], keep='first')
    
    print(f"\n=== {meal.upper()} ===")
    print(f"Total unique foods: {len(unique_foods)}")
    
    if len(unique_foods) > 0:
        print("Available foods:")
        for _, food in unique_foods.iterrows():
            print(f"  - {food['food']} ({food['calories']} kcal)")
    else:
        print("❌ NO FOODS AVAILABLE!")

# Check what conditions have good dinner options
print("\n=== Checking dinner foods by condition ===")
dinner_foods = foods_df[foods_df["meal"] == "dinner"]

conditions = ['diabetes', 'hypertension', 'heart', 'obesity', 'normal']
for condition in conditions:
    if condition == 'normal':
        eligible_dinner = dinner_foods
    else:
        eligible_dinner = dinner_foods[dinner_foods["safe_for"].apply(lambda s: safe_for_match(s, condition))]
    
    unique_dinner = eligible_dinner.drop_duplicates(subset=['food'], keep='first')
    print(f"{condition}: {len(unique_dinner)} dinner foods")