# Backend Fixes Required for Diet Planner

## Current Issues in `diet_planner/app.py`:

### 1. Duplicate Route Definitions (CAUSING CRASHES)
These routes are defined TWICE in your app.py file, causing Flask to crash:

**REMOVE THESE DUPLICATE ROUTES (Keep only the more complete versions):**

#### A. Remove duplicate `/save_meal_plan` (around line 337-365)
```python
@app.route('/save_meal_plan', methods=['POST'])
def save_meal_plan():
    try:
        data = request.json
        user_id = data.get('user_id')
        meal_plan = data.get('meal_plan')
        selected_foods = data.get('selected_foods')
        
        if not all([user_id, meal_plan]):
            return jsonify({'error': 'User ID and meal plan are required'}), 400
        
        conn = sqlite3.connect('diet_planner.db')
        cursor = conn.cursor()
        
        # Delete existing meal plan for user
        cursor.execute('DELETE FROM meal_plans WHERE user_id = ?', (user_id,))
        
        # Save new meal plan
        cursor.execute('''
            INSERT INTO meal_plans (user_id, meal_plan, selected_foods)
            VALUES (?, ?, ?)
        ''', (user_id, json.dumps(meal_plan), json.dumps(selected_foods)))
        
        conn.commit()
        conn.close()
        
        return jsonify({'message': 'Meal plan saved successfully'}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
```

#### B. Remove duplicate `/get_current_meal_plan` (around line 337-370)
```python
@app.route('/get_current_meal_plan/<int:user_id>')
def get_current_meal_plan(user_id):
    try:
        conn = sqlite3.connect('diet_planner.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT meal_plan, selected_foods FROM meal_plans 
            WHERE user_id = ? ORDER BY created_at DESC LIMIT 1
        ''', (user_id,))
        
        result = cursor.fetchone()
        conn.close()
        
        if result:
            meal_plan = json.loads(result[0])
            selected_foods = json.loads(result[1]) if result[1] else {}
            return jsonify({
                'has_plan': True,
                'meal_plan': meal_plan,
                'selected_foods': selected_foods
            }), 200
        else:
            return jsonify({'has_plan': False}), 200
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500
```

#### C. Remove duplicate `/mark_consumed_for_date` (around line 337-380)
```python
@app.route('/mark_consumed_for_date', methods=['POST'])
def mark_consumed_for_date():
    try:
        data = request.json
        user_id = data.get('user_id')
        meal_type = data.get('meal_type')
        date = data.get('date')
        foods = data.get('foods', [])
        
        if not all([user_id, meal_type, date]):
            return jsonify({'error': 'User ID, meal type, and date are required'}), 400
        
        conn = sqlite3.connect('diet_planner.db')
        cursor = conn.cursor()
        
        # Delete existing consumption records for this meal on this date
        cursor.execute('''
            DELETE FROM consumption_log 
            WHERE user_id = ? AND meal_type = ? AND consumed_date = ?
        ''', (user_id, meal_type, date))
        
        # Insert new consumption records for each food
        for food in foods:
            cursor.execute('''
                INSERT INTO consumption_log 
                (user_id, meal_type, food_name, consumed_date, calories, protein, carbs, fat)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (user_id, meal_type, food.get('food', ''), date, 
                  food.get('calories', 0), food.get('protein', 0), 
                  food.get('carbs', 0), food.get('fat', 0)))
        
        conn.commit()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': f'{meal_type.title()} marked as consumed for {date}'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
```

### 2. Model Loading Fix (around line 67-73)
**REPLACE:**
```python
def load_model():
    try:
        with open('diet_model.pkl', 'rb') as f:
            return pickle.load(f)
    except FileNotFoundError:
        return None
```

**WITH:**
```python
def load_model():
    try:
        with open('diet_model.pkl', 'rb') as f:
            return pickle.load(f)
    except (FileNotFoundError, pickle.UnpicklingError, Exception) as e:
        print(f"Warning: Could not load model: {e}")
        return None
```

## How to Fix:

1. **Open `diet_planner/app.py` in VSCode**
2. **Search for duplicate routes** using Ctrl+F:
   - Search: `@app.route('/save_meal_plan'`
   - Search: `@app.route('/get_current_meal_plan'`
   - Search: `@app.route('/mark_consumed_for_date'`
3. **Delete the FIRST occurrence** of each duplicate (keep the later, more complete versions)
4. **Fix the model loading** as shown above
5. **Save the file**

## After Fixes - To Run:

### Backend:
```bash
cd diet_planner
python app.py
```
Should show: `Running on http://127.0.0.1:5000`

### Frontend:
```bash
cd diet-planner-frontend
npm start
```
Should open: `http://localhost:3000`

## All Features Are Preserved:
✅ Beautiful UI with floating icons
✅ Registration with health conditions
✅ Food selection with horizontal scrolling
✅ Weekly meal plan with donut charts
✅ AI Recipe Assistant chatbot
✅ Smart reminders system
✅ Health dashboard with progress tracking
✅ Consumption tracking
✅ Veg/Non-veg filtering
✅ All backend APIs

**Only removing duplicate code that causes crashes!**