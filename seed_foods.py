from app import Food, app, db


FOODS = [
    ("Oats", 300, 12, 45, 5, "Breakfast"),
    ("Eggs", 250, 20, 2, 15, "Breakfast"),
    ("Idli Sambar", 350, 12, 62, 6, "Breakfast"),
    ("Poha", 320, 8, 55, 9, "Breakfast"),
    ("Greek Yogurt Bowl", 280, 20, 35, 6, "Breakfast"),
    ("Chicken Rice", 700, 45, 60, 20, "Lunch"),
    ("Fish Curry Rice", 650, 40, 55, 18, "Lunch"),
    ("Rajma Rice", 620, 22, 95, 12, "Lunch"),
    ("Paneer Rice Bowl", 680, 30, 70, 26, "Lunch"),
    ("Dal Roti Sabzi", 560, 24, 78, 14, "Lunch"),
    ("Salad", 400, 10, 20, 15, "Dinner"),
    ("Paneer Wrap", 500, 25, 35, 18, "Dinner"),
    ("Grilled Chicken Salad", 430, 42, 18, 18, "Dinner"),
    ("Khichdi", 480, 18, 72, 12, "Dinner"),
    ("Vegetable Soup Toast", 360, 12, 48, 10, "Dinner"),
]


def seed_foods():
    added = 0

    for food_name, calories, protein, carbs, fats, meal_type in FOODS:
        existing_food = Food.query.filter_by(
            food_name=food_name,
            meal_type=meal_type,
        ).first()

        if existing_food:
            continue

        db.session.add(
            Food(
                food_name=food_name,
                calories=calories,
                protein=protein,
                carbs=carbs,
                fats=fats,
                meal_type=meal_type,
            )
        )
        added += 1

    db.session.commit()
    return added


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        added_count = seed_foods()

    print(f"Seed complete. Added {added_count} food item(s).")
