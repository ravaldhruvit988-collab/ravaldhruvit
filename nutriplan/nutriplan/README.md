# 🌿 NutriPlan — Diet & Nutrition Tracker

A professional Flask-based diet website with a beautiful, modern UI.

## Features
- **Landing Page** — Stunning hero section with stats and feature showcase
- **Dashboard** — Real-time calorie & macro tracking with progress bars
- **Meal Logger** — Log breakfast, lunch, dinner & snacks from curated database
- **Meal Planner** — Auto-generated 7-day meal plans
- **BMI Calculator** — Instant BMI + TDEE calculation with personalized advice
- **Goal Setting** — Custom calorie & protein goals saved per session
- **Persistent Storage** — Meal logs saved to JSON file

## Tech Stack
- Python 3.10+
- Flask 3.0
- Vanilla JavaScript (no heavy frameworks)
- Google Fonts (DM Serif Display + DM Sans)
- Responsive CSS Grid Layout

## Setup & Run

```bash
# 1. Install dependencies
pip install flask

# 2. Run the app
python app.py

# 3. Open in browser
http://localhost:5000
```

## Project Structure
```
nutriplan/
├── app.py              # Flask routes & API endpoints
├── requirements.txt
├── data/
│   └── user_data.json  # Auto-created, stores meal logs
└── templates/
    ├── base.html        # Shared nav, styles, toast
    ├── index.html       # Landing page
    ├── dashboard.html   # Main tracking dashboard
    ├── meal_planner.html
    └── bmi_calculator.html
```

## Pages & Routes
| Route | Page |
|-------|------|
| `/` | Landing page |
| `/dashboard` | Daily meal tracker |
| `/meal-planner` | Weekly meal planner |
| `/bmi-calculator` | BMI & TDEE calculator |
| `/api/log_meal` | POST: Log a meal |
| `/api/remove_meal` | POST: Remove a meal |
| `/api/save_profile` | POST: Save user goals |
| `/api/bmi` | POST: Calculate BMI |
