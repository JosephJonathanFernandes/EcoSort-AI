from flask import Blueprint, request, jsonify
from collections import Counter
import io
import base64
import matplotlib.pyplot as plt
import random

gamification_bp = Blueprint('gamification', __name__)

# Points mapping for each waste type
ECO_POINTS = {
    "Plastic": 50,
    "Organic": 20,
    "Glass": 30,
    "Metal": 40,
    "Paper": 15,
    "E-Waste": 60,
    "Textiles": 25,
    "Batteries": 55,
    "Medical Waste": 70
}

BADGE_EMOJIS = {
    "Eco Beginner": "🌱",
    "Eco Warrior": "🌿",
    "Eco Hero": "🌳"
}

BADGES = [
    (100, "Eco Beginner"),
    (500, "Eco Warrior"),
    (float('inf'), "Eco Hero")
]

# In-memory storage for submissions
SUBMISSIONS = []

# Sample waste items for the game
WASTE_ITEMS = [
    {"name": "Plastic Bottle", "type": "Plastic"},
    {"name": "Banana Peel", "type": "Organic"},
    {"name": "Glass Jar", "type": "Glass"},
    {"name": "Aluminum Can", "type": "Metal"},
    {"name": "Newspaper", "type": "Paper"},
    {"name": "Old Phone", "type": "E-Waste"},
    {"name": "T-Shirt", "type": "Textiles"},
    {"name": "AA Battery", "type": "Batteries"},
    {"name": "Used Syringe", "type": "Medical Waste"}
]

# Simple global score for demonstration
GAME_STATE = {"score": 0, "current_item": None}

def get_badge(points):
    for threshold, badge in BADGES:
        if points < threshold:
            return badge
    return BADGES[-1][1]

def get_next_badge(points):
    for threshold, badge in BADGES:
        if points < threshold:
            return badge, threshold
    return BADGES[-1][1], None

@gamification_bp.route('/eco-points', methods=['POST'])
def eco_points():
    data = request.get_json(silent=True)
    if not data or 'waste_type' not in data:
        return jsonify({"error": "Missing or invalid data"}), 400

    waste_type = data['waste_type']
    current_points = data.get('current_points', 0)

    try:
        current_points = int(current_points)
    except (ValueError, TypeError):
        return jsonify({"error": "current_points must be an integer"}), 400

    points_earned = ECO_POINTS.get(waste_type)
    if points_earned is None:
        return jsonify({"error": f"Unknown waste type: {waste_type}"}), 400

    total_points = current_points + points_earned
    badge = get_badge(total_points)
    emoji = BADGE_EMOJIS.get(badge, "")
    next_badge, next_threshold = get_next_badge(total_points)
    if next_threshold:
        points_to_next = next_threshold - total_points
        next_badge_info = f"{points_to_next} points to reach {next_badge}!"
    else:
        next_badge_info = "You've reached the highest badge!"

    message = f"🎉 Congrats! You earned {points_earned} eco-points for {waste_type}. {emoji} Your badge: {badge}. {next_badge_info}"

    SUBMISSIONS.append({
        "waste_type": waste_type,
        "points_earned": points_earned,
        "total_points": total_points,
        "badge": badge
    })

    return jsonify({
        "waste_type": waste_type,
        "points_earned": points_earned,
        "total_points": total_points,
        "badge": badge,
        "emoji": emoji,
        "message": message,
        "next_badge_info": next_badge_info
    })

@gamification_bp.route('/eco-points/analysis', methods=['GET'])
def eco_points_analysis():
    if not SUBMISSIONS:
        return jsonify({"message": "No submissions yet."})

    total_submissions = len(SUBMISSIONS)
    total_points = sum(sub['points_earned'] for sub in SUBMISSIONS)
    waste_types = [sub['waste_type'] for sub in SUBMISSIONS]
    most_common_waste = Counter(waste_types).most_common(1)
    most_common_waste_type = most_common_waste[0][0] if most_common_waste else None

    # Generate bar chart for waste type counts
    waste_counts = Counter(waste_types)
    plt.figure(figsize=(6, 4))
    plt.bar(waste_counts.keys(), waste_counts.values(), color='green')
    plt.xlabel('Waste Type')
    plt.ylabel('Count')
    plt.title('Waste Type Distribution')
    plt.tight_layout()

    buf = io.BytesIO()
    plt.savefig(buf, format='png')
    plt.close()
    buf.seek(0)
    img_base64 = base64.b64encode(buf.read()).decode('utf-8')
    img_uri = f"data:image/png;base64,{img_base64}"

    return jsonify({
        "total_submissions": total_submissions,
        "total_points_earned": total_points,
        "most_common_waste_type": most_common_waste_type,
        "waste_type_plot": img_uri
    })

@gamification_bp.route('/eco-points/game', methods=['GET'])
def eco_points_game_get():
    item = random.choice(WASTE_ITEMS)
    GAME_STATE["current_item"] = item
    return jsonify({
        "question": f"What type of waste is '{item['name']}'?",
        "score": GAME_STATE["score"]
    })

@gamification_bp.route('/eco-points/game', methods=['POST'])
def eco_points_game_post():
    data = request.get_json(silent=True)
    answer = data.get('waste_type')
    item = GAME_STATE.get("current_item")
    score = GAME_STATE.get("score", 0)

    if not item or not answer:
        return jsonify({"error": "No active question or missing answer."}), 400

    correct = (answer == item['type'])
    if correct:
        score += 1
        message = f"✅ Correct! '{item['name']}' is {item['type']}."
    else:
        message = f"❌ Incorrect. '{item['name']}' is {item['type']}."

    GAME_STATE["score"] = score
    GAME_STATE["current_item"] = None

    return jsonify({
        "correct": correct,
        "message": message,
        "score": score
    })
