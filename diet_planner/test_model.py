import joblib

# Load the trained model
model = joblib.load("diet_model.pkl")

# Use it to make predictions
sample_input = [[25, 22.5, 300, 150, 5, 27, 3, 40]]  # age, bmi, budget, calories, protein, carbs, fat, price
prediction = model.predict(sample_input)

print("Predicted rating:", prediction[0])
