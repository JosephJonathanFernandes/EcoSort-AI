import json

# Dummy placeholder - replace with Pratik’s ML model
def predict_waste(file):
    return "Plastic"

def load_harm_score(category):
    with open("app/utils/harm_scores.json", "r") as f:
        data = json.load(f)
    return data.get(category, {})

# filepath: app/utils/model.py
def get_points_and_badge(waste_type, action):
    points_map = {
        "Plastic": 50 if action == "Recycle" else 0,
        "Organic": 20 if action == "Compost" else 0,
        "Paper": 15 if action == "Recycle" else 0,
        "Glass": 30 if action == "Reuse" else 0,
        "Metal": 25 if action == "Recycle" else 0,
        "E-Waste": 60 if action == "Dispose" else 0
    }
    points = points_map.get(waste_type, 0)
    # Example: badge logic
    if points < 100:
        badge = "Eco Beginner"
    elif points < 500:
        badge = "Eco Warrior"
    else:
        badge = "Eco Hero"
    return points, badge
