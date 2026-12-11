#!/usr/bin/env python3
"""
Alternative Structured Response Chatbot
Sends response as structured data instead of formatted text
"""

from flask import jsonify
from datetime import datetime
import json

def chat_with_ai_structured(data, get_db_func):
    """Structured AI Recipe Assistant - Returns structured data for frontend formatting"""
    try:
        user_message = data.get("message", "").strip()
        user_id = data.get("user_id")
        current_day = data.get("current_day")
        
        if not user_message:
            return jsonify({"error": "Message is required"}), 400
        
        # If no current_day provided, determine from today's date
        if not current_day:
            today = datetime.now()
            days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
            current_day = days[today.weekday() + 1 if today.weekday() != 6 else 0]
        
        # Get user's health condition
        user_condition = "normal"
        if user_id:
            try:
                conn = get_db_func()
                cur = conn.cursor()
                cur.execute("SELECT health_conditions FROM users WHERE id=?", (user_id,))
                user = cur.fetchone()
                if user and user[0]:
                    user_condition = user[0].split(",")[0].strip().lower()
                conn.close()
            except Exception as e:
                print(f"Error fetching user condition: {e}")
        
        # Get user's meal plan from database
        meal_plan = None
        if user_id:
            try:
                conn = get_db_func()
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
        
        # Check if this is a default questions request
        if user_message.lower() in ['default', 'help', 'suggestions', 'what can you do', 'hello']:
            return get_structured_default_suggestions(current_day, meal_plan)
        
        # Generate structured response
        structured_response = generate_structured_recipe_response(user_message, current_day, meal_plan, user_condition)
        
        return jsonify({
            "response_type": "structured",
            "data": structured_response,
            "current_day": current_day,
            "user_condition": user_condition,
            "timestamp": datetime.now().isoformat()
        })
        
    except Exception as e:
        print(f"Chat error: {e}")
        return jsonify({
            "response_type": "error",
            "message": str(e),
            "timestamp": datetime.now().isoformat()
        })

def get_structured_default_suggestions(current_day, meal_plan):
    """Get structured default suggestions"""
    
    # Get available meals for the current day
    available_meals = []
    day_foods = {}
    
    if meal_plan and current_day in meal_plan:
        day_plan = meal_plan[current_day]
        if 'morning' in day_plan and day_plan['morning']:
            available_meals.append('breakfast')
            day_foods['breakfast'] = [item.get('food', '') for item in day_plan['morning'] if isinstance(item, dict)]
        if 'afternoon' in day_plan and day_plan['afternoon']:
            available_meals.append('lunch')
            day_foods['lunch'] = [item.get('food', '') for item in day_plan['afternoon'] if isinstance(item, dict)]
        if 'dinner' in day_plan and day_plan['dinner']:
            available_meals.append('dinner')
            day_foods['dinner'] = [item.get('food', '') for item in day_plan['dinner'] if isinstance(item, dict)]
    
    if not available_meals:
        available_meals = ['breakfast', 'lunch', 'dinner']
        day_foods = {
            'breakfast': ['Watermelon', 'Oats', 'Boiled Egg'],
            'lunch': ['Chicken', 'Rice', 'Vegetables'],
            'dinner': ['Fish', 'Quinoa', 'Spinach']
        }
    
    suggestions = []
    meal_emojis = {'breakfast': '🌅', 'lunch': '🌞', 'dinner': '🌙'}
    
    for meal in available_meals:
        emoji = meal_emojis.get(meal, '🍽️')
        foods = day_foods.get(meal, [])
        food_list = ', '.join(foods[:3]) if foods else f"{meal} foods"
        suggestions.append({
            "emoji": emoji,
            "meal": meal.title(),
            "foods": food_list,
            "suggestion": f"Help me cook {current_day} {meal} foods"
        })
    
    return jsonify({
        "response_type": "suggestions",
        "data": {
            "title": "🍳 AI Recipe Assistant",
            "subtitle": "Ask me how to prepare your foods!",
            "current_day": current_day,
            "meal_suggestions": suggestions,
            "other_questions": [
                "How to cook [food name]?",
                "Recipe for [specific food]",
                "Healthy cooking tips for [condition]"
            ]
        }
    })

def generate_structured_recipe_response(message, current_day, meal_plan, user_condition):
    """Generate structured recipe response"""
    message_lower = message.lower()
    
    # Detect meal type from user message
    meal_type = None
    if any(word in message_lower for word in ['breakfast', 'morning']):
        meal_type = 'morning'
    elif any(word in message_lower for word in ['lunch', 'afternoon']):
        meal_type = 'afternoon'  
    elif any(word in message_lower for word in ['dinner', 'evening']):
        meal_type = 'dinner'
    
    # Get foods for the detected meal type from the CURRENT DAY
    foods = []
    if meal_type and meal_plan and current_day in meal_plan:
        day_plan = meal_plan[current_day]
        if meal_type in day_plan:
            foods = [item.get('food', '') for item in day_plan[meal_type] if isinstance(item, dict)]
    
    # If no foods found, use defaults
    if not foods:
        sunday_defaults = {
            'morning': ['Banana', 'Apple', 'Watermelon'],
            'afternoon': ['Mixed Steamed Vegetables', 'Steamed Broccoli', 'Steamed Spinach'],
            'dinner': ['Sautéed Spinach', 'Tofu Curry', 'Steamed Asparagus']
        }
        
        general_defaults = {
            'morning': ['Watermelon', 'Oats', 'Boiled Egg'],
            'afternoon': ['Chicken', 'Rice', 'Vegetables'], 
            'dinner': ['Fish', 'Quinoa', 'Spinach']
        }
        
        defaults = sunday_defaults if current_day == 'Sunday' else general_defaults
        foods = defaults.get(meal_type, ['Oats', 'Banana', 'Milk'])
    
    if meal_type:
        meal_name = {'morning': 'Breakfast', 'afternoon': 'Lunch', 'dinner': 'Dinner'}[meal_type]
        
        # Get food instructions
        food_instructions = get_food_instructions_dict()
        
        instructions = []
        for food in foods:
            food_key = food.lower()
            if food_key in food_instructions:
                instruction = food_instructions[food_key]
                instructions.append({
                    "emoji": instruction['emoji'],
                    "food": food,
                    "instruction": instruction['instruction']
                })
            else:
                instructions.append({
                    "emoji": "🔸",
                    "food": food,
                    "instruction": "Fresh and nutritious addition to your meal!"
                })
        
        # Get health tips
        tips = get_condition_tips(user_condition)
        
        return {
            "title": f"🍳 How to Prepare Your {current_day} {meal_name}",
            "intro": f"Today is {current_day} and your {meal_name.lower()} includes: {', '.join(foods)}",
            "guide_text": "Let me guide you through preparing each item:",
            "instructions": instructions,
            "health_tips": {
                "title": f"💡 {current_day} {meal_name} Tips for {get_condition_name(user_condition)}:",
                "tips": tips
            },
            "closing": f"✨ Enjoy your healthy {current_day} {meal_name.lower()}! Have a wonderful day and let me know if you need help with other meals!"
        }
    
    return {"message": "I can help you with breakfast, lunch, or dinner recipes. Please specify which meal you'd like help with!"}

def get_food_instructions_dict():
    """Get food instructions dictionary"""
    return {
        'watermelon': {
            'emoji': '🍉',
            'instruction': 'Cut into wedges, remove seeds if desired. The red flesh is hydrating and refreshing. Perfect for hot days!'
        },
        'banana': {
            'emoji': '🍌', 
            'instruction': 'Peel and eat fresh, or slice into oatmeal. Rich in potassium for heart health and natural energy!'
        },
        'apple': {
            'emoji': '🍎',
            'instruction': 'Wash and eat with skin for maximum fiber, or slice thinly. Great source of antioxidants and vitamin C!'
        },
        'oats': {
            'emoji': '🥣',
            'instruction': 'Use 1/2 cup oats with 1 cup milk or water. Cook on medium heat for 5-7 minutes, stirring occasionally. Add fruits or nuts on top. Heart-healthy and filling!'
        },
        'boiled egg': {
            'emoji': '🥚',
            'instruction': 'Place eggs in cold water, bring to boil. Cook 7-8 minutes for hard-boiled. Cool in ice water, peel carefully. Perfect protein source!'
        }
    }

def get_condition_name(condition):
    """Get proper condition name for display"""
    condition_names = {
        'normal': 'bp',
        'diabetes': 'Diabetes',
        'heart': 'Heart Health',
        'bp': 'bp',
        'hypertension': 'bp',
        'obesity': 'Weight Management'
    }
    return condition_names.get(condition, 'bp')

def get_condition_tips(condition):
    """Get condition-specific tips"""
    condition_tips = {
        'normal': [
            'Use minimal salt - flavor with herbs',
            'Include potassium-rich foods', 
            'Avoid processed foods',
            'Stay hydrated with water'
        ],
        'bp': [
            'Use minimal salt - flavor with herbs',
            'Include potassium-rich foods',
            'Avoid processed foods', 
            'Stay hydrated with water'
        ]
    }
    
    return condition_tips.get(condition, condition_tips['normal'])