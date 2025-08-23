import json
import os

# Dummy placeholder - replace with Pratik’s ML model
def predict_waste(file):
    return "Plastic"

def load_harm_scores():
    path = os.path.join(os.path.dirname(__file__), 'harm_scores.json')
    with open(path, 'r') as f:
        return json.load(f)

def get_harm_info(waste_type):
    scores = load_harm_scores()
    return scores.get(waste_type, None)

def get_advice(waste_type, lang="en"):
    info = get_harm_info(waste_type)
    if not info:
        return None
    if lang == "es":
        return info.get("advice_es", info.get("advice"))
    return info.get("advice")

def get_recycling_tips(waste_type):
    info = get_harm_info(waste_type)
    if not info:
        return None
    return info.get("recycling_tips")


