from flask import Blueprint, render_template, request
from app.utils.model import predict_waste, load_harm_scores, get_points_and_badge

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        if 'file' in request.files:
            img = request.files['file']
            waste_type = predict_waste(img)
            harm_scores = load_harm_scores()
            harm = harm_scores.get(waste_type, {})
            action = harm.get('advice', '').split()[0]  # crude action extraction
            points, badge = get_points_and_badge(waste_type, action)
            result = {
                'waste_type': waste_type,
                'decomposition': harm.get('decomposition'),
                'eco_score': harm.get('eco_score'),
                'advice': harm.get('advice'),
                'points': points,
                'badge': badge
            }
    return render_template('index.html', result=result)