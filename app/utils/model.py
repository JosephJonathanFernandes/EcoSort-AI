import json

# Dummy placeholder - replace with Pratik’s ML model
def predict_waste(file):
    return "Plastic"

def load_harm_score(category):
    with open("app/utils/harm_scores.json", "r") as f:
        data = json.load(f)
    return data.get(category, {})
