"""
Core application for Waste Segregation AI
"""

import os
from typing import Dict, Any, Optional
from flask import Flask, Blueprint
from werkzeug.utils import secure_filename

from src.config.settings import config
from src.utils.logging import logger, setup_logging
from src.models.waste_classifier import get_waste_classifier
from src.services.gamification import get_gamification_service

class WasteSegregationApp:
    """
    Main application class for Waste Segregation AI
    """

    def __init__(self):
        """Initialize the application"""
        self.app = self._create_flask_app()
        self.classifier = get_waste_classifier()
        self.gamification = get_gamification_service()

        # Setup logging
        setup_logging(
            log_level="DEBUG" if config.app.debug else "INFO",
            log_file="waste_ai.log" if not config.app.debug else None
        )

        logger.info("Waste Segregation AI application initialized")

    def _create_flask_app(self) -> Flask:
        """Create and configure Flask application"""
        app = Flask(__name__)

        # Configure Flask
        app.config['SECRET_KEY'] = config.app.secret_key
        app.config['DEBUG'] = config.app.debug

        # Configure uploads
        upload_folder = config.upload.upload_folder
        os.makedirs(upload_folder, exist_ok=True)
        app.config['UPLOAD_FOLDER'] = upload_folder
        app.config['ALLOWED_EXTENSIONS'] = set(config.upload.allowed_extensions)
        app.config['MAX_CONTENT_LENGTH'] = config.upload.max_file_size

        logger.info(f"Upload folder: {upload_folder}")
        logger.info(f"Allowed extensions: {config.upload.allowed_extensions}")
        logger.info(f"Max file size: {config.upload.max_file_size / (1024 * 1024)}MB")

        return app

    def register_blueprints(self, blueprints: Dict[str, Blueprint]) -> None:
        """
        Register Flask blueprints

        Args:
            blueprints: Dictionary of blueprint names to Blueprint objects
        """
        for name, blueprint in blueprints.items():
            self.app.register_blueprint(blueprint)
            logger.info(f"Registered blueprint: {name}")

    def get_flask_app(self) -> Flask:
        """Get the Flask application instance"""
        return self.app

    def classify_waste(self, image_path: str, username: str = "eco_user") -> Dict[str, Any]:
        """
        Classify waste and handle gamification

        Args:
            image_path: Path to the image file
            username: Username for tracking points

        Returns:
            Dictionary with classification results and gamification data
        """
        try:
            # Classify waste
            prediction = self.classifier.predict(image_path)

            if prediction['success']:
                # Add eco points to user
                gamification_result = self.gamification.add_eco_points(
                    username,
                    prediction['eco_points'],
                    prediction['category']
                )

                # Combine results
                result = {
                    **prediction,
                    'user_data': gamification_result['user'],
                    'badge_unlocked': gamification_result['badge_unlocked'],
                    'new_points': gamification_result['new_points']
                }

                logger.info(f"Successfully classified {prediction['category']} with confidence {prediction['confidence']:.2f}")
                return result
            else:
                logger.warning("Classification failed, using fallback")
                return prediction

        except Exception as e:
            logger.error(f"Classification error: {str(e)}")
            return {
                'category': 'error',
                'confidence': 0.0,
                'success': False,
                'error': str(e)
            }

    def allowed_file(self, filename: str) -> bool:
        """
        Check if a file is allowed for upload

        Args:
            filename: Filename to check

        Returns:
            True if file is allowed, False otherwise
        """
        return ('.' in filename and
                filename.rsplit('.', 1)[1].lower() in self.app.config['ALLOWED_EXTENSIONS'])

    def secure_upload(self, file) -> Optional[str]:
        """
        Securely handle file upload

        Args:
            file: File object from Flask request

        Returns:
            Secure filename if successful, None otherwise
        """
        try:
            if file.filename == '':
                logger.warning("Empty filename in upload")
                return None

            if not self.allowed_file(file.filename):
                logger.warning(f"File type not allowed: {file.filename}")
                return None

            filename = secure_filename(file.filename)
            filepath = os.path.join(self.app.config['UPLOAD_FOLDER'], filename)

            # Ensure filename is unique
            counter = 1
            while os.path.exists(filepath):
                name, ext = os.path.splitext(filename)
                filename = f"{name}_{counter}{ext}"
                filepath = os.path.join(self.app.config['UPLOAD_FOLDER'], filename)
                counter += 1

            file.save(filepath)
            logger.info(f"File saved: {filepath}")
            return filename

        except Exception as e:
            logger.error(f"File upload error: {str(e)}")
            return None

# Singleton instance
_app = None

def get_application() -> WasteSegregationApp:
    """Get the singleton application instance"""
    global _app
    if _app is None:
        _app = WasteSegregationApp()
    return _app
