
# Flask Diet Planner V2

## Features
- Flask backend
- PostgreSQL database
- Weekly meal planner
- Food recommendation engine
- Add food system
- Dynamic calorie calculations

---

# TECH STACK

- Python
- Flask
- PostgreSQL
- HTML
- CSS

---

# SETUP GUIDE

## 1. Install PostgreSQL

Create database:

CREATE DATABASE dietplanner;

---

## 2. Install Python Dependencies

Open terminal inside project folder:

pip install -r requirements.txt

---

## 3. Update PostgreSQL Password

Open app.py

Replace:

postgresql://postgres:password@localhost/dietplanner

with your actual PostgreSQL password.

Example:

postgresql://postgres:mypassword@localhost/dietplanner

---

## 4. Run Application

python app.py

---

## 5. Open Browser

http://127.0.0.1:5000

---

# IMPORTANT

Before generating meal plans:
1. Open /add-food
2. Add foods for:
   - Breakfast
   - Lunch
   - Dinner

OR

Run sample_foods.sql inside PostgreSQL.

You can also seed foods with Python:

python seed_foods.py

---

# ROUTES

/                -> Home
/add-food        -> Add foods
/foods           -> View food database
/generate-plan   -> Generate weekly meal plan
