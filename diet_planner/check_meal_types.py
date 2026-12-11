import pandas as pd

# Load the dataset and check meal types
training_df = pd.read_csv("training_dataset.csv")
foods_df = training_df[['food', 'meal']].drop_duplicates()

print("=== Meal types in dataset ===")
meal_counts = foods_df['meal'].value_counts()
print(meal_counts)

print("\n=== Unique meal values ===")
unique_meals = sorted(foods_df['meal'].unique())
for meal in unique_meals:
    print(f"'{meal}'")

# Check if there are any 'evening' meals
evening_foods = foods_df[foods_df['meal'] == 'evening']
print(f"\nFoods with 'evening' meal: {len(evening_foods)}")

dinner_foods = foods_df[foods_df['meal'] == 'dinner']
print(f"Foods with 'dinner' meal: {len(dinner_foods)}")