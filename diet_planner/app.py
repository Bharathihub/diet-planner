from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from models import init_db
from datetime import datetime, timedelta
import pytz
import bcrypt
import pandas as pd
import joblib

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Initialize DB tables
init_db()

# Load ML model once (on app startup)
model = joblib.load("diet_model.pkl")

# Load foods dataset from training data
try:
    # Load from training dataset and extract unique foods
    training_df = pd.read_csv("training_dataset.csv")
    foods_df = training_df[['food', 'calories', 'protein', 'carbs', 'fat', 'safe_for', 'meal', 'price']].drop_duplicates()
except Exception as e:
    print(f"Error loading foods dataset: {e}")
    # Create a minimal fallback dataset
    foods_df = pd.DataFrame({
        'food': ['Apple', 'Banana', 'Rice'],
        'calories': [95, 105, 130],
        'protein': [0.5, 1.3, 2.7],
        'carbs': [25, 27, 28],
        'fat': [0.3, 0.4, 0.3],
        'safe_for': ['normal', 'normal', 'normal'],
        'meal': ['morning', 'morning', 'afternoon'],
        'price': [20, 15, 30]
    })

# Normalize column names for safety
foods_df.columns = [c.strip().lower() for c in foods_df.columns]

# Ensure required columns exist or provide sensible defaults
required_cols = ["food", "calories", "protein", "carbs", "fat", "safe_for", "meal"]
for col in required_cols:
    if col not in foods_df.columns:
        raise ValueError(f"Missing required column in foods dataset: {col}")

# Provide a fallback price if not present
if "price" not in foods_df.columns:
    foods_df["price"] = 50  # default price for testing/prototyping


def get_db():
    return sqlite3.connect("diet_planner.db")


# ---------------- Home ----------------
@app.route("/")
def home():
    return "✅ Diet Planner API is running!"


# ---------------- Register ----------------
@app.route("/register", methods=["POST"])
def register_user():
    try:
        data = request.json or {}

        # Validate required fields
        required = ["name", "age", "weight", "height", "health_conditions", "password"]
        missing = [f for f in required if not data.get(f)]
        if missing:
            return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

        # Hash password
        import bcrypt
        hashed_pw = bcrypt.hashpw(data["password"].encode("utf-8"), bcrypt.gensalt())

        conn = get_db()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO users (name, age, weight, height, activity_level, health_conditions, password, email, phone)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data["name"],
            int(data["age"]),
            float(data["weight"]),
            float(data["height"]),
            data.get("activity_level", ""),   # safe default
            data["health_conditions"],
            hashed_pw,
            data.get("email", ""),            # optional
            data.get("phone", "")             # optional
        ))
        conn.commit()
        conn.close()

        return jsonify({"message": "User registered successfully!"})
    except Exception as e:
        print("Register error:", e)  # shows exact error in terminal
        return jsonify({"error": "Registration failed"}), 500




# ---------------- Login ----------------
@app.route("/login", methods=["POST"])
def login_user():
    data = request.json or {}
    try:
        name = data["name"]
        password = data["password"]

        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT id, password FROM users WHERE name=?", (name,))
        row = cur.fetchone()
        conn.close()

        if not row:
            return jsonify({"error": "Invalid credentials"}), 401

        user_id, stored_pw = row
        # stored_pw may be bytes; ensure type compatibility
        if isinstance(stored_pw, str):
            stored_pw = stored_pw.encode("utf-8")

        if bcrypt.checkpw(password.encode("utf-8"), stored_pw):
            return jsonify({"message": "Login successful!", "user_id": user_id})
        else:
            return jsonify({"error": "Invalid credentials"}), 401

    except KeyError as e:
        return jsonify({"error": f"Missing field: {str(e)}"}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ---------------- AI Diet Plan (ML + DB user) ----------------
@app.route("/ai_dietplan/<int:user_id>", methods=["POST", "GET"])
def ai_dietplan(user_id):
    """
    GET: optionally supply ?budget=300 to override user's budget
    POST: supply JSON {budget: 300} to override user's budget
    Uses user's stored age/weight/height/health_conditions to compute BMI and condition.
    """
    # Read override budget if provided
    budget_override = None
    if request.method == "GET":
        budget_override = request.args.get("budget", type=float)
    else:
        body = request.json or {}
        budget_override = body.get("budget")

    # Fetch user profile from DB
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT age, weight, height, activity_level, health_conditions FROM users WHERE id=?", (user_id,))
    user = cur.fetchone()
    conn.close()

    if not user:
        return jsonify({"error": "User not found"}), 404

    age, weight, height, activity_level, health_conditions = user
    bmi = round(weight / ((height / 100) ** 2), 2)

    # Condition selection: first condition or "normal"
    conditions = [c.strip().lower() for c in (health_conditions or "normal").split(",") if c.strip()]
    condition = conditions[0] if conditions else "normal"

    # Filter foods safe for condition
    def safe_for_match(s):
        if pd.isna(s):
            return False
        # support multiple values like "diabetes, hypertension"
        vals = [x.strip().lower() for x in str(s).split(",")]
        
        # If user condition is "normal", return all foods
        # If user has a specific condition, check if food is safe for that condition
        if condition == "normal":
            return True  # All foods are safe for normal condition
        else:
            return condition in vals

    eligible = foods_df[foods_df["safe_for"].apply(safe_for_match)].copy()

    if eligible.empty:
        return jsonify({"error": f"No foods found for condition '{condition}'"}), 404

    # Determine budget
    budget = float(budget_override) if budget_override is not None else 300.0  # default if not provided

    # Build predictions for each meal type separately
    meal_types = ['morning', 'afternoon', 'dinner']
    selected = []
    total_cost = 0.0
    budget_per_meal = budget / 3  # Divide budget equally among meals
    
    for meal_type in meal_types:
        meal_foods = eligible[eligible["meal"] == meal_type]
        meal_recommendations = []
        
        for _, food in meal_foods.iterrows():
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
            # Model predicts rating
            rating = float(model.predict(sample_input)[0])
            meal_recommendations.append({
                "food": str(food["food"]),
                "meal": str(food["meal"]),
                "price": float(food["price"]),
                "rating": rating
            })
        
        # Sort by predicted rating (high → low) for this meal
        meal_recommendations.sort(key=lambda x: x["rating"], reverse=True)
        
        # Select foods for this meal within budget
        meal_cost = 0.0
        for item in meal_recommendations:
            if meal_cost + item["price"] <= budget_per_meal:
                selected.append(item)
                meal_cost += item["price"]
                total_cost += item["price"]

    return jsonify({
        "user_id": user_id,
        "age": age,
        "bmi": bmi,
        "condition": condition,
        "budget": budget,
        "total_cost": round(total_cost, 2),
        "recommended_foods": selected
    })


# ---------------- Feedback ----------------
@app.route("/feedback", methods=["POST"])
def submit_feedback():
    data = request.json or {}
    try:
        user_id = int(data["user_id"])
        rating = int(data["rating"])
        notes = str(data.get("notes", "")).strip()

        conn = get_db()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO feedback (user_id, rating, notes)
            VALUES (?, ?, ?)
        """, (user_id, rating, notes))
        conn.commit()
        conn.close()
        return jsonify({"message": "Feedback submitted successfully!"})
    except KeyError as e:
        return jsonify({"error": f"Missing field: {str(e)}"}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ---------------- Smart Reminders ----------------
@app.route("/reminder", methods=["POST"])
def add_reminder():
    data = request.json or {}
    try:
        user_id = int(data["user_id"])
        r_type = str(data["type"]).lower()

        conn = get_db()
        cur = conn.cursor()

        reminders_to_add = []

        if r_type in ["water", "food"]:
            # Expect 'time' as "HH:MM" or "YYYY-MM-DD HH:MM"
            reminders_to_add.append({
                "user_id": user_id,
                "type": r_type,
                "message": data.get("message", f"{r_type.capitalize()} reminder"),
                "time": data["time"],
                "last_checkup": None,
                "frequency": None
            })

        elif r_type == "doctor":
            last_checkup_str = data["last_checkup"]  # "YYYY-MM-DD"
            frequency = str(data["frequency"]).lower()

            last_checkup = datetime.strptime(last_checkup_str, "%Y-%m-%d")

            if frequency == "weekly":
                next_checkup = last_checkup + timedelta(weeks=1)
            elif frequency == "monthly":
                month = last_checkup.month + 1 if last_checkup.month < 12 else 1
                year = last_checkup.year if last_checkup.month < 12 else last_checkup.year + 1
                next_checkup = last_checkup.replace(year=year, month=month)
            else:
                conn.close()
                return jsonify({"error": "Invalid frequency"}), 400

            # Localize to IST
            tz = pytz.timezone("Asia/Kolkata")
            next_checkup_local = tz.localize(next_checkup)

            # Day-before reminder
            reminders_to_add.append({
                "user_id": user_id,
                "type": "doctor",
                "message": f"Doctor visit tomorrow ({next_checkup_local.date()})",
                "time": (next_checkup_local - timedelta(days=1)).strftime("%Y-%m-%d %H:%M"),
                "last_checkup": last_checkup_str,
                "frequency": frequency
            })
            # Same-day reminder
            reminders_to_add.append({
                "user_id": user_id,
                "type": "doctor",
                "message": f"Doctor visit today ({next_checkup_local.date()})",
                "time": next_checkup_local.strftime("%Y-%m-%d %H:%M"),
                "last_checkup": last_checkup_str,
                "frequency": frequency
            })

        else:
            conn.close()
            return jsonify({"error": "Invalid reminder type"}), 400

        for r in reminders_to_add:
            cur.execute("""
                INSERT INTO reminders (user_id, type, message, time, last_checkup, frequency)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (r["user_id"], r["type"], r["message"], r["time"], r["last_checkup"], r["frequency"]))

        conn.commit()
        conn.close()
        return jsonify({"message": "Reminders added successfully!", "reminders": reminders_to_add})

    except KeyError as e:
        return jsonify({"error": f"Missing field: {str(e)}"}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/reminders/<int:user_id>", methods=["GET"])
def get_reminders(user_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT type, message, time, last_checkup, frequency FROM reminders WHERE user_id=?", (user_id,))
    rows = cur.fetchall()
    conn.close()

    reminder_list = [
        {"type": r[0], "message": r[1], "time": r[2], "last_checkup": r[3], "frequency": r[4]}
        for r in rows
    ]
    return jsonify({"user_id": user_id, "reminders": reminder_list})


# ---------------- Run App ----------------
if __name__ == "__main__":
    app.run(debug=True)
