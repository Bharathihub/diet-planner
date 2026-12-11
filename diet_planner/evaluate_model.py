import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import numpy as np

def evaluate_diet_model():
    """Evaluate the Diet Planner Decision Tree model with proper train/test split"""
    
    # Load the dataset
    df = pd.read_csv("training_dataset.csv")
    
    # Prepare features and target
    # We need to create synthetic user data for training since the dataset contains food info
    # Let's create a synthetic dataset for model evaluation
    
    print("📊 Creating synthetic user-food rating dataset for evaluation...")
    
    # Create synthetic user profiles
    np.random.seed(42)  # For reproducible results
    n_samples = 1000
    
    # Generate synthetic user data
    ages = np.random.randint(18, 80, n_samples)
    weights = np.random.normal(70, 15, n_samples)
    heights = np.random.normal(170, 10, n_samples)
    bmis = weights / ((heights/100) ** 2)
    budgets = np.random.uniform(200, 500, n_samples)
    
    # Sample foods from dataset
    food_samples = df.sample(n_samples, replace=True).reset_index(drop=True)
    
    # Create features
    X = pd.DataFrame({
        'age': ages,
        'bmi': bmis,
        'budget': budgets,
        'calories': food_samples['calories'],
        'protein': food_samples['protein'],
        'carbs': food_samples['carbs'],
        'fat': food_samples['fat'],
        'price': food_samples['price']
    })
    
    # Create synthetic ratings based on health logic
    # Higher rating for foods that match health conditions
    ratings = []
    for i in range(n_samples):
        age = ages[i]
        bmi = bmis[i]
        calories = food_samples.iloc[i]['calories']
        protein = food_samples.iloc[i]['protein']
        price = food_samples.iloc[i]['price']
        budget = budgets[i]
        
        # Base rating
        rating = 3.0
        
        # Age-based preferences
        if age > 50:
            rating += 0.5 if protein > 10 else -0.3
        
        # BMI-based preferences
        if bmi > 25:  # Overweight
            rating += 0.8 if calories < 150 else -0.5
        elif bmi < 18.5:  # Underweight
            rating += 0.6 if calories > 200 else -0.4
        
        # Budget considerations
        if price <= budget * 0.1:  # Affordable
            rating += 0.4
        elif price > budget * 0.2:  # Expensive
            rating -= 0.6
        
        # Protein preferences
        if protein > 15:
            rating += 0.3
        
        # Add some randomness
        rating += np.random.normal(0, 0.3)
        
        # Clip rating between 1 and 5
        rating = max(1, min(5, rating))
        ratings.append(round(rating, 1))
    
    y = np.array(ratings)
    
    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
    
    print(f"📈 Dataset split: {len(X_train)} training samples, {len(X_test)} testing samples")
    
    # Train the model
    model = DecisionTreeClassifier(random_state=42, max_depth=10, min_samples_split=5)
    model.fit(X_train, y_train)
    
    # Make predictions
    y_train_pred = model.predict(X_train)
    y_test_pred = model.predict(X_test)
    
    # Calculate accuracies
    train_accuracy = accuracy_score(y_train, y_train_pred)
    test_accuracy = accuracy_score(y_test, y_test_pred)
    
    print("\n" + "="*50)
    print("🎯 DIET PLANNER MODEL EVALUATION RESULTS")
    print("="*50)
    print(f"📊 Training Accuracy: {train_accuracy:.3f} ({train_accuracy*100:.1f}%)")
    print(f"📊 Testing Accuracy:  {test_accuracy:.3f} ({test_accuracy*100:.1f}%)")
    print(f"📊 Model Generalization: {abs(train_accuracy - test_accuracy):.3f}")
    
    if abs(train_accuracy - test_accuracy) < 0.1:
        print("✅ Good generalization - Low overfitting")
    else:
        print("⚠️  High variance - Possible overfitting")
    
    # Feature importance
    feature_names = X.columns
    importances = model.feature_importances_
    
    print("\n📋 Feature Importance:")
    for name, importance in zip(feature_names, importances):
        print(f"   {name}: {importance:.3f}")
    
    # Save the trained model
    joblib.dump(model, "diet_model.pkl")
    print("\n💾 Model saved as 'diet_model.pkl'")
    
    return train_accuracy, test_accuracy

if __name__ == "__main__":
    train_acc, test_acc = evaluate_diet_model()