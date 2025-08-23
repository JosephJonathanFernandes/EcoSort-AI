from flask import Blueprint, render_template, request
from app.utils.model import predict_waste, load_harm_scores, get_points_and_badge

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def index():
    prediction = None
    harm = None
    if request.method == 'POST':
        if 'file' in request.files:
            img = request.files['file']
            waste_type = predict_waste(img)
            harm_scores = load_harm_scores()
            harm = harm_scores.get(waste_type, {})
            action = harm.get('advice', '').split()[0]
            points, badge = get_points_and_badge(waste_type, action)
            harm['points'] = points
            harm['badge'] = badge
            prediction = waste_type
    return render_template('index.html', prediction=prediction, harm=harm)