import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, mean_squared_error, r2_score
import joblib
import numpy as np

def evaluate_current_model():
    """Evaluate the current Diet Planner model"""
    
    # Load the existing model
    try:
        model = joblib.load("diet_model.pkl")
        print("✅ Loaded existing model")
    except:
        print("❌ No existing model found, training new one...")
        return train_new_model()
    
    # Load the dataset
    df = pd.read_csv("training_dataset.csv")
    
    # Create test data similar to how the model is used in production
    print("📊 Creating evaluation dataset...")
    
    # Sample some foods and create user scenarios
    n_samples = 200
    np.random.seed(42)
    
    # Generate realistic user profiles
    ages = np.random.randint(20, 70, n_samples)
    weights = np.random.normal(70, 12, n_samples)
    heights = np.random.normal(170, 8, n_samples)
    bmis = weights / ((heights/100) ** 2)
    budgets = np.random.uniform(250, 400, n_samples)
    
    # Sample foods from dataset
    food_samples = df.sample(n_samples, replace=True).reset_index(drop=True)
    
    # Create feature matrix
    X_test = []
    expected_ratings = []
    
    for i in range(n_samples):
        features = [
            ages[i],
            bmis[i], 
            budgets[i],
            food_samples.iloc[i]['calories'],
            food_samples.iloc[i]['protein'],
            food_samples.iloc[i]['carbs'],
            food_samples.iloc[i]['fat'],
            food_samples.iloc[i]['price']
        ]
        X_test.append(features)
        
        # Create expected rating based on health logic
        age = ages[i]
        bmi = bmis[i]
        calories = food_samples.iloc[i]['calories']
        protein = food_samples.iloc[i]['protein']
        price = food_samples.iloc[i]['price']
        budget = budgets[i]
        
        # Simple rating logic
        rating = 3.0
        if bmi > 25 and calories < 150: rating += 1.0  # Good for overweight
        if protein > 10: rating += 0.5  # High protein bonus
        if price <= budget * 0.15: rating += 0.5  # Affordable bonus
        if age > 50 and protein > 8: rating += 0.3  # Senior protein needs
        
        # Add some variation
        rating += np.random.normal(0, 0.2)
        rating = max(1.0, min(5.0, rating))
        expected_ratings.append(rating)
    
    X_test = np.array(X_test)
    y_expected = np.array(expected_ratings)
    
    # Make predictions
    y_pred = model.predict(X_test)
    
    # Calculate metrics
    mse = mean_squared_error(y_expected, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_expected, y_pred)
    
    # Calculate accuracy within tolerance
    tolerance = 0.5  # Within 0.5 rating points
    accurate_predictions = np.abs(y_expected - y_pred) <= tolerance
    accuracy = np.mean(accurate_predictions)
    
    print("\n" + "="*60)
    print("🎯 DIET PLANNER MODEL PERFORMANCE EVALUATION")
    print("="*60)
    print(f"📊 Prediction Accuracy (±0.5): {accuracy:.3f} ({accuracy*100:.1f}%)")
    print(f"📊 Root Mean Square Error: {rmse:.3f}")
    print(f"📊 R² Score: {r2:.3f}")
    print(f"📊 Mean Predicted Rating: {np.mean(y_pred):.2f}")
    print(f"📊 Mean Expected Rating: {np.mean(y_expected):.2f}")
    
    # Performance interpretation
    if accuracy >= 0.85:
        print("✅ Excellent model performance!")
    elif accuracy >= 0.75:
        print("✅ Good model performance!")
    elif accuracy >= 0.65:
        print("⚠️  Fair model performance")
    else:
        print("❌ Poor model performance - needs improvement")
    
    # Show some example predictions
    print("\n📋 Sample Predictions:")
    for i in range(5):
        print(f"   Expected: {y_expected[i]:.2f}, Predicted: {y_pred[i]:.2f}, Diff: {abs(y_expected[i] - y_pred[i]):.2f}")
    
    return accuracy, rmse, r2

def train_new_model():
    """Train a new model and evaluate it"""
    print("🔄 Training new Decision Tree model...")
    
    # Create synthetic training data
    np.random.seed(42)
    n_train = 1000
    
    # Load food data
    df = pd.read_csv("training_dataset.csv")
    
    # Generate training data
    X_train = []
    y_train = []
    
    for i in range(n_train):
        # Random user profile
        age = np.random.randint(18, 80)
        weight = np.random.normal(70, 15)
        height = np.random.normal(170, 10)
        bmi = weight / ((height/100) ** 2)
        budget = np.random.uniform(200, 500)
        
        # Random food
        food = df.sample(1).iloc[0]
        
        features = [age, bmi, budget, food['calories'], food['protein'], 
                   food['carbs'], food['fat'], food['price']]
        
        # Generate rating based on logic
        rating = 3.0
        if bmi > 25 and food['calories'] < 150: rating += 1.0
        if food['protein'] > 10: rating += 0.5
        if food['price'] <= budget * 0.15: rating += 0.5
        if age > 50 and food['protein'] > 8: rating += 0.3
        
        rating += np.random.normal(0, 0.3)
        rating = max(1.0, min(5.0, rating))
        
        X_train.append(features)
        y_train.append(rating)
    
    # Train model
    model = DecisionTreeClassifier(random_state=42, max_depth=8)
    model.fit(X_train, y_train)
    
    # Save model
    joblib.dump(model, "diet_model.pkl")
    print("💾 New model trained and saved!")
    
    # Evaluate
    return evaluate_current_model()

if __name__ == "__main__":
    accuracy, rmse, r2 = evaluate_current_model()
    print(f"\n🎯 Final Model Accuracy: {accuracy*100:.1f}%")