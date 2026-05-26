
from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
import random

app = Flask(__name__)

# PostgreSQL Connection
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:1234@localhost/dietplanner'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ---------------- MODELS ---------------- #

class Food(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    food_name = db.Column(db.String(100))
    calories = db.Column(db.Integer)
    protein = db.Column(db.Integer)
    carbs = db.Column(db.Integer)
    fats = db.Column(db.Integer)
    meal_type = db.Column(db.String(50))

class MealPlan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    day = db.Column(db.String(20))
    breakfast = db.Column(db.String(100))
    lunch = db.Column(db.String(100))
    dinner = db.Column(db.String(100))
    total_calories = db.Column(db.Integer)

# ---------------- ROUTES ---------------- #

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate-plan", methods=["POST"])
def generate_plan():

    weight = float(request.form["weight"])
    target_weight = float(request.form["target_weight"])

    maintenance = weight * 30

    if target_weight < weight:
        target_calories = maintenance - 500
        goal = "Weight Loss"
    else:
        target_calories = maintenance + 300
        goal = "Weight Gain"

    breakfast_foods = Food.query.filter_by(meal_type="Breakfast").all()
    lunch_foods = Food.query.filter_by(meal_type="Lunch").all()
    dinner_foods = Food.query.filter_by(meal_type="Dinner").all()

    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

    weekly_plan = []

    for day in days:

        breakfast = random.choice(breakfast_foods)
        lunch = random.choice(lunch_foods)
        dinner = random.choice(dinner_foods)

        total = breakfast.calories + lunch.calories + dinner.calories

        weekly_plan.append({
            "day": day,
            "breakfast": breakfast.food_name,
            "lunch": lunch.food_name,
            "dinner": dinner.food_name,
            "calories": total
        })

    return render_template(
        "meal_plan.html",
        weekly_plan=weekly_plan,
        goal=goal,
        target_calories=int(target_calories)
    )

@app.route("/foods")
def foods():
    foods = Food.query.all()
    return render_template("foods.html", foods=foods)

@app.route("/add-food", methods=["GET", "POST"])
def add_food():

    if request.method == "POST":

        food = Food(
            food_name=request.form["food_name"],
            calories=int(request.form["calories"]),
            protein=int(request.form["protein"]),
            carbs=int(request.form["carbs"]),
            fats=int(request.form["fats"]),
            meal_type=request.form["meal_type"]
        )

        db.session.add(food)
        db.session.commit()

        return redirect("/foods")

    return render_template("add_food.html")

# ---------------- MAIN ---------------- #

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)