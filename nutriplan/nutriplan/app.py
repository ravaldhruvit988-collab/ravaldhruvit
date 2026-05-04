from flask import Flask, render_template, request, jsonify, redirect, url_for, session
import json
import os
from datetime import datetime, date
import uuid

app = Flask(__name__)
app.secret_key = 'nutriplan_secret_key_2024'

DATA_FILE = 'data/user_data.json'

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return {"users": {}, "meals": {}, "logs": {}}

def save_data(data):
    os.makedirs('data', exist_ok=True)
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

MEAL_DATABASE = {
    "breakfast": [
        {"name": "Oatmeal with Berries", "calories": 320, "protein": 12, "carbs": 58, "fat": 6, "emoji": "🥣"},
        {"name": "Greek Yogurt Parfait", "calories": 280, "protein": 18, "carbs": 35, "fat": 8, "emoji": "🍓"},
        {"name": "Avocado Toast", "calories": 350, "protein": 9, "carbs": 32, "fat": 20, "emoji": "🥑"},
        {"name": "Egg White Omelette", "calories": 180, "protein": 24, "carbs": 4, "fat": 6, "emoji": "🍳"},
        {"name": "Banana Smoothie", "calories": 260, "protein": 8, "carbs": 48, "fat": 5, "emoji": "🍌"},
    ],
    "lunch": [
        {"name": "Grilled Chicken Salad", "calories": 420, "protein": 38, "carbs": 18, "fat": 22, "emoji": "🥗"},
        {"name": "Quinoa Buddha Bowl", "calories": 480, "protein": 16, "carbs": 65, "fat": 18, "emoji": "🍲"},
        {"name": "Turkey Wrap", "calories": 390, "protein": 28, "carbs": 42, "fat": 12, "emoji": "🌯"},
        {"name": "Lentil Soup", "calories": 310, "protein": 18, "carbs": 45, "fat": 6, "emoji": "🍜"},
        {"name": "Tuna Sandwich", "calories": 360, "protein": 30, "carbs": 38, "fat": 10, "emoji": "🥪"},
    ],
    "dinner": [
        {"name": "Baked Salmon & Veggies", "calories": 520, "protein": 42, "carbs": 22, "fat": 28, "emoji": "🐟"},
        {"name": "Chicken Stir Fry", "calories": 450, "protein": 35, "carbs": 40, "fat": 16, "emoji": "🍗"},
        {"name": "Vegetable Curry", "calories": 380, "protein": 14, "carbs": 55, "fat": 14, "emoji": "🍛"},
        {"name": "Grilled Steak & Salad", "calories": 580, "protein": 48, "carbs": 12, "fat": 36, "emoji": "🥩"},
        {"name": "Pasta Primavera", "calories": 440, "protein": 16, "carbs": 72, "fat": 12, "emoji": "🍝"},
    ],
    "snack": [
        {"name": "Mixed Nuts", "calories": 180, "protein": 5, "carbs": 8, "fat": 16, "emoji": "🥜"},
        {"name": "Apple & Peanut Butter", "calories": 200, "protein": 6, "carbs": 28, "fat": 8, "emoji": "🍎"},
        {"name": "Protein Bar", "calories": 220, "protein": 20, "carbs": 25, "fat": 6, "emoji": "🍫"},
        {"name": "Hummus & Veggies", "calories": 150, "protein": 6, "carbs": 18, "fat": 7, "emoji": "🥦"},
        {"name": "Cottage Cheese", "calories": 160, "protein": 22, "carbs": 8, "fat": 4, "emoji": "🧀"},
    ]
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    user_id = session.get('user_id', str(uuid.uuid4()))
    session['user_id'] = user_id
    data = load_data()
    today = str(date.today())
    today_logs = data.get('logs', {}).get(user_id, {}).get(today, [])
    total_calories = sum(m.get('calories', 0) for m in today_logs)
    total_protein = sum(m.get('protein', 0) for m in today_logs)
    total_carbs = sum(m.get('carbs', 0) for m in today_logs)
    total_fat = sum(m.get('fat', 0) for m in today_logs)
    user_profile = data.get('users', {}).get(user_id, {
        'name': 'Guest', 'calorie_goal': 2000, 'protein_goal': 150, 'weight': 70
    })
    return render_template('dashboard.html',
        today_logs=today_logs,
        total_calories=total_calories,
        total_protein=total_protein,
        total_carbs=total_carbs,
        total_fat=total_fat,
        user_profile=user_profile,
        meal_database=MEAL_DATABASE,
        today=today
    )

@app.route('/api/log_meal', methods=['POST'])
def log_meal():
    user_id = session.get('user_id', str(uuid.uuid4()))
    session['user_id'] = user_id
    meal_data = request.json
    today = str(date.today())
    data = load_data()
    if 'logs' not in data:
        data['logs'] = {}
    if user_id not in data['logs']:
        data['logs'][user_id] = {}
    if today not in data['logs'][user_id]:
        data['logs'][user_id][today] = []
    meal_data['logged_at'] = datetime.now().strftime('%H:%M')
    data['logs'][user_id][today].append(meal_data)
    save_data(data)
    return jsonify({'success': True})

@app.route('/api/remove_meal', methods=['POST'])
def remove_meal():
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({'success': False})
    idx = request.json.get('index')
    today = str(date.today())
    data = load_data()
    logs = data.get('logs', {}).get(user_id, {}).get(today, [])
    if 0 <= idx < len(logs):
        logs.pop(idx)
        data['logs'][user_id][today] = logs
        save_data(data)
    return jsonify({'success': True})

@app.route('/api/save_profile', methods=['POST'])
def save_profile():
    user_id = session.get('user_id', str(uuid.uuid4()))
    session['user_id'] = user_id
    profile = request.json
    data = load_data()
    if 'users' not in data:
        data['users'] = {}
    data['users'][user_id] = profile
    save_data(data)
    return jsonify({'success': True})

@app.route('/api/bmi', methods=['POST'])
def calculate_bmi():
    body = request.json
    weight = float(body.get('weight', 70))
    height = float(body.get('height', 170)) / 100
    bmi = round(weight / (height ** 2), 1)
    if bmi < 18.5:
        category = "Underweight"
        advice = "Focus on nutrient-dense foods to reach a healthy weight."
    elif bmi < 25:
        category = "Normal weight"
        advice = "Great job! Maintain your healthy lifestyle."
    elif bmi < 30:
        category = "Overweight"
        advice = "Reduce calorie intake slightly and increase activity."
    else:
        category = "Obese"
        advice = "Consult a nutritionist for a tailored diet plan."
    tdee = round(10 * weight + 6.25 * (height * 100) - 5 * int(body.get('age', 30)) + 5)
    return jsonify({'bmi': bmi, 'category': category, 'advice': advice, 'tdee': tdee})

@app.route('/meal-planner')
def meal_planner():
    return render_template('meal_planner.html', meal_database=MEAL_DATABASE)

@app.route('/bmi-calculator')
def bmi_calculator():
    return render_template('bmi_calculator.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
