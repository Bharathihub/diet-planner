import pandas as pd

# Load the dataset the same way the app does
try:
    training_df = pd.read_csv("training_dataset.csv")
    foods_df = training_df[['food', 'calories', 'protein', 'carbs', 'fat', 'safe_for', 'meal', 'price']].drop_duplicates()
    print("Original foods_df columns:", list(foods_df.columns))
    print("Original foods_df shape:", foods_df.shape)
    print("Has veg_type column:", 'veg_type' in foods_df.columns)
    
    # Check if veg_type is missing from the extracted columns
    print("\nFull training_df columns:", list(training_df.columns))
    print("Full training_df shape:", training_df.shape)
    
    # Check veg_type distribution in full dataset
    if 'veg_type' in training_df.columns:
        print("\nVeg type distribution in full dataset:")
        print(training_df['veg_type'].value_counts())
    
except Exception as e:
    print(f"Error: {e}")