from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import sqlite3
import hashlib
import pickle
import pandas as pd
from datetime import datetime, timedelta
import random
import json
import os

app = Flask(__name__)
CORS(app)

# Database setup
def init_db():
    conn = sqlite3.connect('diet_planner.db')
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            weight REAL NOT NULL,
            height REAL NOT NULL,
            health_conditions TEXT,
            diet_preference TEXT,
            password TEXT NOT NULL
        )
    ''')
    
    # Meal plans table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS meal_plans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            meal_plan TEXT,
            selected_foods TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Consumption tracking table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS consumption_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            meal_type TEXT,
            food_name TEXT,
            calories REAL,
            protein REAL,
            carbs REAL,
            fat REAL,
            consumed_date DATE,
            consumed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Saved meal plans table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS saved_meal_plans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            plan_data TEXT,
            selected_foods TEXT,
            week_start_date TEXT,
            week_end_date TEXT,
            is_active BOOLEAN DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    ''')
    
    conn.commit()
    conn.close()

def get_db():
    """Get database connection"""
    return sqlite3.connect('diet_planner.db')

# Load the trained model
def load_model():
    try:
        with open('diet_model.pkl', 'rb') as f:
            return pickle.load(f)
    except (FileNotFoundError, pickle.UnpicklingError, Exception) as e:
        print(f"Warning: Could not load model: {e}")
        return None

# Load dataset
def load_dataset():
    try:
        return pd.read_csv('training_dataset.csv')
    except FileNotFoundError:
        return pd.DataFrame()

model = load_model()
dataset = load_dataset()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/register', methods=['POST'])
def register():
    try:
        data = request.json
        name = data.get('name')
        age = data.get('age')
        weight = data.get('weight')
        height = data.get('height')
        health_conditions = data.get('health_conditions', 'normal')
        diet_preference = data.get('diet_preference', 'veg')
        password = data.get('password')
        
        if not all([name, age, weight, height, password]):
            return jsonify({'error': 'All fields are required'}), 400
        
        # Hash password
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        
        conn = sqlite3.connect('diet_planner.db')
        cursor = conn.cursor()
        
        # Check if user already exists
        cursor.execute('SELECT id FROM users WHERE name = ?', (name,))
        if cursor.fetchone():
            return jsonify({'error': 'User already exists'}), 400
        
        # Insert new user
        cursor.execute('''
            INSERT INTO users (name, age, weight, height, health_conditions, diet_preference, password)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (name, age, weight, height, health_conditions, diet_preference, password_hash))
        
        conn.commit()
        conn.close()
        
        return jsonify({'message': 'User registered successfully'}), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/login', methods=['POST'])
def login():
    try:
        data = request.json
        name = data.get('name')
        password = data.get('password')
        
        if not all([name, password]):
            return jsonify({'error': 'Name and password are required'}), 400
        
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        
        conn = sqlite3.connect('diet_planner.db')
        cursor = conn.cursor()
        
        cursor.execute('SELECT id, name FROM users WHERE name = ? AND password = ?', 
                      (name, password_hash))
        user = cursor.fetchone()
        
        conn.close()
        
        if user:
            return jsonify({'user_id': user[0], 'name': user[1]}), 200
        else:
            return jsonify({'error': 'Invalid credentials'}), 401
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/available_foods/<int:user_id>')
def get_available_foods(user_id):
    try:
        conn = sqlite3.connect('diet_planner.db')
        cursor = conn.cursor()
        
        # Get user details
        cursor.execute('SELECT health_conditions, diet_preference FROM users WHERE id = ?', (user_id,))
        user = cursor.fetchone()
        conn.close()
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        health_condition, diet_preference = user
        
        if dataset.empty:
            return jsonify({'error': 'Dataset not available'}), 500
        
        # Filter foods based on health condition and diet preference
        filtered_foods = dataset.copy()
        
        # Filter by health condition
        if health_condition and health_condition != 'normal':
            # Check if the condition is in the safe_for column (comma-separated values)
            if 'safe_for' in filtered_foods.columns:
                filtered_foods = filtered_foods[filtered_foods['safe_for'].str.contains(health_condition, na=False)]
        
        # Filter by diet preference
        if diet_preference == 'veg':
            if 'veg_type' in filtered_foods.columns:
                filtered_foods = filtered_foods[filtered_foods['veg_type'] == 'veg']
        
        # Group by meal type
        foods_by_meal = {
            'morning': [],
            'afternoon': [],
            'dinner': []
        }
        
        for meal_type in ['morning', 'afternoon', 'dinner']:
            meal_foods = filtered_foods[filtered_foods['meal'] == meal_type]
            
            for _, food in meal_foods.iterrows():
                foods_by_meal[meal_type].append({
                    'food': food['food'],
                    'calories': float(food['calories']),
                    'protein': float(food['protein']),
                    'carbs': float(food['carbs']),
                    'fat': float(food['fat']),
                    'veg_type': food.get('veg_type', 'veg')  # Include veg_type information
                })
        
        return jsonify({'foods_by_meal': foods_by_meal}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/generate_weekly_meal_plan', methods=['POST'])
def generate_weekly_meal_plan():
    try:
        import random
        data = request.json
        user_id = data.get('user_id')
        selected_foods = data.get('selected_foods', {})
        
        if not user_id:
            return jsonify({'error': 'User ID is required'}), 400
        
        # Get user details
        conn = sqlite3.connect('diet_planner.db')
        cursor = conn.cursor()
        cursor.execute('SELECT health_conditions, diet_preference FROM users WHERE id = ?', (user_id,))
        user = cursor.fetchone()
        
        if not user:
            conn.close()
            return jsonify({'error': 'User not found'}), 404
        
        health_condition, diet_preference = user
        
        # Generate weekly meal plan with rotation
        days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
        weekly_plan = {}
        used_foods = {}  # Track used foods to avoid repetition
        
        for day_index, day in enumerate(days):
            daily_plan = {}
            
            for meal_type in ['morning', 'afternoon', 'dinner']:
                user_selected = selected_foods.get(meal_type, [])
                daily_meals = []
                
                if user_selected:
                    # Add user selected foods - rotate through them each day
                    user_selected_copy = [f.copy() for f in user_selected]
                    selected_idx = day_index % len(user_selected_copy)
                    selected_food = user_selected_copy[selected_idx]
                    selected_food['isUserSelected'] = True
                    daily_meals.append(selected_food)
                
                # Get recommended foods
                if dataset.empty:
                    conn.close()
                    return jsonify({'error': 'Dataset not available'}), 500
                
                # Get available foods for this meal type
                # training_dataset.csv uses 'meal' column (not meal_type)
                filtered_foods = dataset[dataset['meal'] == meal_type].copy()
                
                # Apply health condition filter
                if health_condition and health_condition != 'normal':
                    if 'safe_for' in filtered_foods.columns:
                        filtered_foods = filtered_foods[filtered_foods['safe_for'].str.contains(health_condition, na=False)]
                
                # Apply diet preference filter
                if diet_preference == 'veg':
                    if 'veg_type' in filtered_foods.columns:
                        filtered_foods = filtered_foods[filtered_foods['veg_type'] == 'veg']
                
                # Exclude user selected foods from recommendations
                selected_food_names = [f['food'] for f in user_selected]
                available_foods = filtered_foods[~filtered_foods['food'].isin(selected_food_names)]
                
                # Initialize tracking for this meal type if not exists
                if meal_type not in used_foods:
                    used_foods[meal_type] = []
                
                # Get recommended foods, avoiding recently used ones
                needed_foods = 3 - len(daily_meals)
                if len(available_foods) >= needed_foods:
                    # Sort by which foods haven't been used recently
                    available_list = available_foods.to_dict('records')
                    available_list.sort(key=lambda x: used_foods[meal_type].count(x['food']))
                    
                    for i in range(needed_foods):
                        if i < len(available_list):
                            food = available_list[i]
                            daily_meals.append({
                                'food': food['food'],
                                'calories': float(food['calories']),
                                'protein': float(food['protein']),
                                'carbs': float(food['carbs']),
                                'fat': float(food['fat']),
                                'isUserSelected': False
                            })
                            used_foods[meal_type].append(food['food'])
                
                daily_plan[meal_type] = daily_meals
            
            weekly_plan[day] = daily_plan
        
        conn.close()
        return jsonify({'meal_plan': weekly_plan}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ---------------- AI Recipe Chatbot ----------------
@app.route("/chat", methods=["POST"])
def chat_with_ai():
    """AI Recipe Assistant - Provides cooking instructions based on user's meal plan"""
    data = request.json or {}
    try:
        user_message = data.get("message", "").strip()
        user_id = data.get("user_id")
        
        if not user_message:
            return jsonify({"error": "Message is required"}), 400
        
        # Get current day
        today = datetime.now()
        days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
        current_day = days[today.weekday() + 1 if today.weekday() != 6 else 0]
        
        # Get user's meal plan from database
        meal_plan = None
        if user_id:
            try:
                conn = get_db()
                cur = conn.cursor()
                cur.execute("""
                    SELECT plan_data FROM saved_meal_plans 
                    WHERE user_id=? AND is_active=1
                    ORDER BY created_at DESC
                    LIMIT 1
                """, (user_id,))
                plan_row = cur.fetchone()
                if plan_row:
                    meal_plan = json.loads(plan_row[0])
                conn.close()
            except Exception as e:
                print(f"Error fetching meal plan: {e}")
        
        # Generate response based on user message
        response = generate_recipe_response(user_message, current_day, meal_plan)
        
        return jsonify({
            "response": response,
            "current_day": current_day,
            "timestamp": datetime.now().isoformat()
        })
        
    except Exception as e:
        print(f"Chat error: {e}")
        return jsonify({
            "response": "I'm your AI Recipe Assistant! Ask me how to prepare your meals like 'Help me cook breakfast foods' or 'How to prepare dinner?'",
            "timestamp": datetime.now().isoformat()
        })

def generate_recipe_response(message, current_day, meal_plan):
    """Generate recipe response based on user message and meal plan"""
    message_lower = message.lower()
    
    # Detect meal type from user message
    meal_type = None
    if any(word in message_lower for word in ['breakfast', 'morning']):
        meal_type = 'morning'
    elif any(word in message_lower for word in ['lunch', 'afternoon']):
        meal_type = 'afternoon'  
    elif any(word in message_lower for word in ['dinner', 'evening']):
        meal_type = 'dinner'
    
    # Get foods for the detected meal type
    foods = []
    if meal_type and meal_plan and current_day in meal_plan:
        day_plan = meal_plan[current_day]
        if meal_type in day_plan:
            foods = [item.get('food', '') for item in day_plan[meal_type] if isinstance(item, dict)]
    
    # If no foods found, use defaults
    if not foods:
        defaults = {
            'morning': ['Watermelon', 'Oats', 'Boiled Egg'],
            'afternoon': ['Chicken', 'Rice', 'Vegetables'], 
            'dinner': ['Fish', 'Quinoa', 'Spinach']
        }
        foods = defaults.get(meal_type, ['Oats', 'Banana', 'Milk'])
    
    # Build response like the reference image
    if meal_type:
        meal_name = {'morning': 'Breakfast', 'afternoon': 'Lunch', 'dinner': 'Dinner'}[meal_type]
        
        response = f"🍳 **How to Prepare Your {current_day} {meal_name}**\n"
        response += f"Today is {current_day} and your {meal_name.lower()} includes: {', '.join(foods)}\n"
        response += "Let me guide you through preparing each item:\n\n"
        
        # Add cooking instructions for each food
        food_instructions = {
            'watermelon': '🍉 **Watermelon:** Cut into wedges, remove seeds if desired. The red flesh is hydrating and refreshing. Perfect for hot days!',
            'oats': '🥣 **Oats:** Use 1/2 cup oats with 1 cup milk or water. Cook on medium heat for 5-7 minutes, stirring occasionally. Add fruits or nuts on top. Heart-healthy and filling!',
            'boiled egg': '🥚 **Boiled Egg:** Place eggs in cold water, bring to boil. Cook 7-8 minutes for hard-boiled. Cool in ice water, peel carefully. Perfect protein source!',
            'chicken': '🍗 **Chicken:** Grill with herbs for 6-7 minutes per side, or boil in water for 20-25 minutes. Remove skin for healthier option.',
            'rice': '🍚 **Rice:** Boil in 2:1 water ratio for 18-20 minutes. Brown rice is preferred for more fiber.',
            'fish': '🐟 **Fish:** Grill with lemon and herbs for 5 minutes per side, or steam with ginger for 10-12 minutes.',
            'vegetables': '🥬 **Vegetables:** Steam for 5-7 minutes or sauté with minimal oil. Add garlic and herbs for flavor.',
            'spinach': '🥬 **Spinach:** Sauté with 1 tbsp oil for 2-3 minutes, add garlic. Rich in iron and vitamins.',
            'quinoa': '🌾 **Quinoa:** Rinse and cook in 2:1 water ratio for 15 minutes. Complete protein and gluten-free.',
            'banana': '🍌 **Banana:** Eat fresh or blend into smoothie with milk. High in potassium for heart health.',
            'milk': '🥛 **Milk:** Drink plain or warm with turmeric. Rich in calcium and protein.'
        }
        
        for food in foods:
            food_key = food.lower()
            if food_key in food_instructions:
                response += food_instructions[food_key] + "\n"
            else:
                response += f"🔸 **{food}:** Fresh and nutritious addition to your meal!\n"
        
        # Add health tips
        response += f"\n💡 **{current_day} {meal_name} Tips for bp:**\n"
        response += "• Use minimal salt - flavor with herbs\n"
        response += "• Include potassium-rich foods\n" 
        response += "• Avoid processed foods\n"
        response += "• Stay hydrated with water\n"
        
        response += f"\n✨ Enjoy your healthy {current_day} {meal_name.lower()}! Have a wonderful day and let me know if you need help with other meals!"
        
        return response
    
    # Default response for general queries
    return "I'm your AI Recipe Assistant! 🍳\n\nAsk me how to prepare your foods!\n\nTry asking:\n• 'Help me cook breakfast foods'\n• 'How to prepare lunch?'\n• 'Suggest me dinner recipe'"

# ---------------- Run App ----------------
if __name__ == "__main__":
    init_db()
    app.run(debug=True)