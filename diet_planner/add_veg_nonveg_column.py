import pandas as pd

# Read the current dataset
df = pd.read_csv("training_dataset.csv")

# Define non-vegetarian foods
non_veg_foods = [
    "Boiled Egg", "Egg White", "Egg Sandwich", "Grilled Chicken Breast", 
    "Grilled Chicken", "Chicken Curry", "Baked Chicken", "Chicken Sandwich",
    "Grilled Fish", "Fish Curry", "Steamed Fish", "Grilled Salmon", 
    "Fish Sandwich", "Tuna Salad", "Prawns", "Mutton Curry", "Beef Steak"
]

# Add veg_type column
def classify_food(food_name):
    if food_name in non_veg_foods:
        return "non-veg"
    else:
        return "veg"

df['veg_type'] = df['food'].apply(classify_food)

# Reorder columns to put veg_type after food
columns = ['food', 'veg_type', 'meal', 'calories', 'protein', 'carbs', 'fat', 'safe_for', 'price']
df = df[columns]

# Save updated dataset
df.to_csv("training_dataset.csv", index=False)

print("✅ Added veg/non-veg classification to training dataset!")
print(f"Total foods: {len(df)}")
print(f"Vegetarian foods: {len(df[df['veg_type'] == 'veg'])}")
print(f"Non-vegetarian foods: {len(df[df['veg_type'] == 'non-veg'])}")

# Show sample data
print("\nSample data:")
print(df[['food', 'veg_type']].head(10))