from flask import Blueprint, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename
import os, random

main = Blueprint("main", __name__)

# --- Mock Data ---
user_data = {
    'username': 'eco_user',
    'eco_points': 350,
    'rank': 5,
    'harm_avoided': '12.5 kg CO2',
    'streak': 7
}

leaderboard_data = [
    {'rank': 1, 'username': 'green_warrior', 'points': 520, 'badges': 8},
    {'rank': 2, 'username': 'eco_master', 'points': 480, 'badges': 7},
    {'rank': 3, 'username': 'planet_saver', 'points': 450, 'badges': 6},
    {'rank': 4, 'username': 'recycle_hero', 'points': 400, 'badges': 5},
    {'rank': 5, 'username': 'eco_user', 'points': 350, 'badges': 4},
    {'rank': 6, 'username': 'earth_friend', 'points': 300, 'badges': 3},
    {'rank': 7, 'username': 'waste_reducer', 'points': 250, 'badges': 3},
    {'rank': 8, 'username': 'green_beginner', 'points': 200, 'badges': 2},
    {'rank': 9, 'username': 'eco_newbie', 'points': 150, 'badges': 1},
    {'rank': 10, 'username': 'starter_recycler', 'points': 100, 'badges': 1}
]

badges_data = [
    {'id': 1, 'name': 'Plastic Pioneer', 'description': 'Recycled 10 plastic items', 'unlocked': True, 'progress': 100},
    {'id': 2, 'name': 'Paper Protector', 'description': 'Recycled 15 paper items', 'unlocked': True, 'progress': 100},
    {'id': 3, 'name': 'Glass Guardian', 'description': 'Recycled 5 glass items', 'unlocked': True, 'progress': 100},
    {'id': 4, 'name': 'Metal Master', 'description': 'Recycled 8 metal items', 'unlocked': True, 'progress': 100},
    {'id': 5, 'name': 'Compost Champion', 'description': 'Composted 20 organic items', 'unlocked': False, 'progress': 60},
    {'id': 6, 'name': 'E-Waste Eliminator', 'description': 'Properly disposed of 3 electronic items', 'unlocked': False, 'progress': 33},
    {'id': 7, 'name': 'Streak Superstar', 'description': 'Maintained a 14-day recycling streak', 'unlocked': False, 'progress': 50},
    {'id': 8, 'name': 'Eco Influencer', 'description': 'Referred 5 friends to the platform', 'unlocked': False, 'progress': 20}
]

# --- Helpers ---
def allowed_file(filename, app):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def classify_waste(filename):
    waste_types = ['plastic bottle', 'paper', 'glass jar', 'aluminum can', 'cardboard', 'organic waste']
    waste_type = random.choice(waste_types)

    harm_scores = {
        'plastic bottle': 8.5,
        'paper': 4.2,
        'glass jar': 6.8,
        'aluminum can': 9.1,
        'cardboard': 3.5,
        'organic waste': 2.0
    }

    harm_score = harm_scores.get(waste_type, 5.0)
    eco_points = int(harm_score * 1.5)

    badge_unlocked = None
    if random.random() < 0.3:
        for badge in badges_data:
            if not badge['unlocked']:
                badge_unlocked = badge['name']
                break

    return {'category': waste_type, 'harm_score': harm_score, 'eco_points': eco_points, 'badge_unlocked': badge_unlocked}

# --- Routes ---
@main.route('/')
def index():
    return render_template('index.html', user=user_data)

@main.route('/upload', methods=['GET', 'POST'])
def upload():
    result = None
    if request.method == 'POST':
        if 'file' not in request.files:
            return redirect(request.url)
        
        file = request.files['file']
        if file.filename == '':
            return redirect(request.url)

        if file and allowed_file(file.filename, main.app):
            filename = secure_filename(file.filename)
            filepath = os.path.join(main.app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)

            result = classify_waste(filename)
            user_data['eco_points'] += result['eco_points']

            return render_template('upload.html', result=result, file_url=url_for('static', filename=f'uploads/{filename}'))
    return render_template('upload.html', result=None)

@main.route('/leaderboard')
def leaderboard():
    return render_template('leaderboard.html', leaderboard=leaderboard_data, current_user=user_data['username'])

@main.route('/badges')
def badges():
    return render_template('badges.html', badges=badges_data)
