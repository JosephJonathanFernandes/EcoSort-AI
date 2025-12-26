
"""
Web routes for Waste Segregation AI

This module defines all HTTP endpoints for the web application, including:
- Home page
- File upload/classification
- Leaderboard
- Badges
- Health check
- About page

Routes are registered as a Flask Blueprint for modularity.
"""


from flask import Blueprint, render_template, request, redirect, url_for, current_app
import os

from src.core.application import get_application
from src.utils.logging import logger


# Create the main blueprint for all web routes
main = Blueprint('main', __name__)

# Get the singleton application instance
app_instance = get_application()


@main.route('/')
def index():
    """
    Home page route.
    Displays the main dashboard for the user.
    """
    try:
        user_data = app_instance.gamification.get_user_data("eco_user")
        return render_template('index.html', user=user_data)
    except Exception as e:
        logger.error(f"Error in index route: {str(e)}")
        return render_template('index.html', user=None), 500


@main.route('/upload', methods=['GET', 'POST'])
def upload():
    """
    File upload and classification route.
    Handles GET (show upload form) and POST (process uploaded file, run classification).
    """
    result = None
    file_url = None

    if request.method == 'POST':
        try:
            # Check for file in request
            if 'file' not in request.files:
                logger.warning("No file part in upload request")
                return redirect(request.url)

            file = request.files['file']
            if file.filename == '':
                logger.warning("Empty filename in upload")
                return redirect(request.url)

            # Secure upload and save file
            filename = app_instance.secure_upload(file)
            if not filename:
                logger.warning("File upload failed validation")
                return redirect(request.url)

            # Classify waste using the ML model
            filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            classification_result = app_instance.classify_waste(filepath, "eco_user")

            # Prepare result for template rendering
            result = {
                'category': classification_result.get('category', 'unknown'),
                'confidence': classification_result.get('confidence', 0.0),
                'eco_points': classification_result.get('eco_points', 0),
                'badge_unlocked': classification_result.get('badge_unlocked'),
                'harm_info': classification_result.get('harm_info', {}),
                'advice': classification_result.get('advice'),
                'recycling_tips': classification_result.get('recycling_tips'),
                'success': classification_result.get('success', False),
                'fallback': classification_result.get('fallback', False)
            }

            file_url = url_for('static', filename=f'uploads/{filename}')
            logger.info(f"Classification result: {result['category']} ({result['confidence']:.2f})")

        except Exception as e:
            logger.error(f"Error in upload route: {str(e)}")
            result = {
                'category': 'error',
                'confidence': 0.0,
                'eco_points': 0,
                'badge_unlocked': None,
                'harm_info': {},
                'advice': "An error occurred during classification.",
                'recycling_tips': None,
                'success': False,
                'error': str(e)
            }

    return render_template('upload.html', result=result, file_url=file_url)


@main.route('/leaderboard')
def leaderboard():
    """
    Leaderboard route.
    Displays the top users and their eco points/badges.
    """
    try:
        leaderboard_data = app_instance.gamification.get_leaderboard()
        current_user = app_instance.gamification.get_user_data("eco_user")
        return render_template('leaderboard.html',
                             leaderboard=leaderboard_data,
                             current_user=current_user.username)
    except Exception as e:
        logger.error(f"Error in leaderboard route: {str(e)}")
        return render_template('leaderboard.html',
                             leaderboard=[],
                             current_user="eco_user"), 500


@main.route('/badges')
def badges():
    """
    Badges route.
    Shows all badges and their unlock status for the user.
    """
    try:
        badges_data = app_instance.gamification.get_badges()
        return render_template('badges.html', badges=badges_data)
    except Exception as e:
        logger.error(f"Error in badges route: {str(e)}")
        return render_template('badges.html', badges=[]), 500


@main.route('/health')
def health():
    """
    Health check endpoint.
    Returns a simple status for monitoring.
    """
    return {"status": "healthy", "version": "1.0.0"}


@main.route('/about')
def about():
    """
    About page.
    Static information about the project.
    """
    return render_template('about.html')
