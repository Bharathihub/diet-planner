import pandas as pd
import joblib

# Load the dataset and model
training_df = pd.read_csv("training_dataset.csv")
foods_df = training_df[['food', 'calories', 'protein', 'carbs', 'fat', 'safe_for', 'meal', 'price']].drop_duplicates()
foods_df.columns = [c.strip().lower() for c in foods_df.columns]

# Load ML model
model = joblib.load("diet_model.pkl")

# Test parameters (similar to user_id=2)
age = 25
bmi = 22.0
budget = 300.0
condition = "normal"

print(f"Testing with: age={age}, bmi={bmi}, budget={budget}, condition={condition}")
print(f"Total foods in dataset: {len(foods_df)}")

# Filter foods safe for condition
def safe_for_match(s):
    if pd.isna(s):
        return False
    vals = [x.strip().lower() for x in str(s).split(",")]
    if condition == "normal":
        return True
    else:
        return condition in vals

eligible = foods_df[foods_df["safe_for"].apply(safe_for_match)].copy()
print(f"Eligible foods after condition filter: {len(eligible)}")

# Check dinner foods specifically
dinner_foods = eligible[eligible["meal"] == "dinner"]
print(f"Dinner foods available: {len(dinner_foods)}")
print("Sample dinner foods:")
print(dinner_foods[['food', 'price', 'safe_for']].head())

# Build predictions for dinner foods
dinner_recommendations = []
for _, food in dinner_foods.iterrows():
    sample_input = [[
        age,
        bmi,
        budget,
        float(food["calories"]),
        float(food["protein"]),
        float(food["carbs"]),
        float(food["fat"]),
        float(food["price"])
    ]]
    rating = float(model.predict(sample_input)[0])
    dinner_recommendations.append({
        "food": str(food["food"]),
        "meal": str(food["meal"]),
        "price": float(food["price"]),
        "rating": rating
    })

print(f"\nDinner recommendations generated: {len(dinner_recommendations)}")
dinner_recommendations.sort(key=lambda x: x["rating"], reverse=True)

# Check budget filtering
selected_dinner = []
total_cost = 0.0
for item in dinner_recommendations:
    if total_cost + item["price"] <= budget:
        selected_dinner.append(item)
        total_cost += item["price"]
    else:
        print(f"Skipped {item['food']} (price: {item['price']}) - would exceed budget")

print(f"\nDinner foods within budget: {len(selected_dinner)}")
print("Selected dinner foods:")
for food in selected_dinner[:5]:
    print(f"  {food['food']} - ₹{food['price']} (rating: {food['rating']:.2f})")