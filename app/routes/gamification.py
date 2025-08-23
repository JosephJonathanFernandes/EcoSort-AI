from flask import Blueprint, request, jsonify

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

    return jsonify({
        "waste_type": waste_type,
        "points_earned": points_earned,
        "total_points": total_points,
        "badge": badge,
        "emoji": emoji,
        "message": message,
        "next_badge_info": next_badge_info
    })
