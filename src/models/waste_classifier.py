"""
Waste classification model using YOLO
"""

import os
import json
from typing import Dict, Any, Optional
from pathlib import Path
from ultralytics import YOLO
import torch

from src.config.settings import config
from src.utils.logging import logger, ModelError

class WasteClassifier:
    """
    Waste classification model using YOLO for image-based waste type detection
    """

    def __init__(self, model_path: Optional[str] = None):
        """
        Initialize the waste classifier

        Args:
            model_path: Path to the YOLO model file
        """
        self.model_path = model_path or config.model.model_path
        self.model = self._load_model()
        self.harm_scores = self._load_harm_scores()

    def _load_model(self) -> YOLO:
        """Load the YOLO model from file"""
        try:
            if not os.path.exists(self.model_path):
                raise FileNotFoundError(f"Model file not found at {self.model_path}")

            logger.info(f"Loading YOLO model from {self.model_path}")
            return YOLO(self.model_path)
        except Exception as e:
            logger.error(f"Failed to load model: {str(e)}")
            raise ModelError(f"Model loading failed: {str(e)}", e)

    def _load_harm_scores(self) -> Dict[str, Any]:
        """Load environmental harm scores for waste types"""
        try:
            harm_scores_path = Path(__file__).parent.parent.parent / "app" / "utils" / "harm_scores.json"
            if not harm_scores_path.exists():
                # Fallback to default scores
                return self._get_default_harm_scores()

            with open(harm_scores_path, 'r') as f:
                return json.load(f)
        except Exception as e:
            logger.warning(f"Failed to load harm scores: {str(e)}")
            return self._get_default_harm_scores()

    def _get_default_harm_scores(self) -> Dict[str, Any]:
        """Default harm scores if JSON file is missing"""
        return {
            'plastic': {'harm_score': 8.5, 'advice': 'Plastic takes 400+ years to decompose. Recycle or reuse.', 'recycling_tips': 'Rinse and dry before recycling.'},
            'paper': {'harm_score': 4.2, 'advice': 'Paper decomposes in 2-6 weeks. Recycle or compost.', 'recycling_tips': 'Remove staples and plastic windows.'},
            'glass': {'harm_score': 6.8, 'advice': 'Glass takes 1-2 million years to decompose. Always recycle.', 'recycling_tips': 'Separate by color if possible.'},
            'metal': {'harm_score': 9.1, 'advice': 'Metal mining causes significant environmental damage. Recycle metals.', 'recycling_tips': 'Clean and separate different metal types.'},
            'cardboard': {'harm_score': 3.5, 'advice': 'Cardboard decomposes in 2 months. Recycle or compost.', 'recycling_tips': 'Flatten boxes to save space.'},
            'organic': {'harm_score': 2.0, 'advice': 'Organic waste produces methane in landfills. Compost instead.', 'recycling_tips': 'Use a compost bin for food scraps.'},
            'electronic': {'harm_score': 12.0, 'advice': 'E-waste contains toxic materials. Use proper e-waste recycling.', 'recycling_tips': 'Find certified e-waste recyclers.'},
            'textile': {'harm_score': 5.5, 'advice': 'Textiles take years to decompose. Donate or recycle.', 'recycling_tips': 'Clean and dry before donating.'},
            'other': {'harm_score': 6.0, 'advice': 'Check local recycling guidelines for this item.', 'recycling_tips': 'When in doubt, check with your local waste management.'},
            'unknown': {'harm_score': 5.0, 'advice': 'Unable to classify this waste type. Check manually.', 'recycling_tips': 'Consult local recycling guidelines.'}
        }

    def predict(self, image_path: str) -> Dict[str, Any]:
        """
        Predict waste type from an image

        Args:
            image_path: Path to the image file

        Returns:
            Dictionary with prediction results including:
            - category: waste type
            - confidence: prediction confidence (0-1)
            - harm_info: environmental impact information
            - eco_points: calculated eco points
            - success: boolean indicating success
        """
        try:
            # Validate input
            if not os.path.exists(image_path):
                raise ValidationError(f"Image file not found: {image_path}")

            # Run model prediction
            results = self.model(image_path)
            probs = results[0].probs
            confidence = float(probs.top1conf)
            class_id = int(probs.top1)
            class_name = self.model.names[class_id]

            # Check confidence threshold
            if confidence < config.model.confidence_threshold:
                logger.warning(f"Low confidence prediction ({confidence:.2f}) for {class_name}")
                return self._create_fallback_prediction()

            # Get additional information
            harm_info = self.harm_scores.get(class_name.lower(), self.harm_scores['unknown'])
            eco_points = self._calculate_eco_points(class_name, confidence)

            return {
                'category': class_name,
                'confidence': confidence,
                'harm_info': harm_info,
                'eco_points': eco_points,
                'success': True,
                'class_id': class_id
            }

        except Exception as e:
            logger.error(f"Prediction failed: {str(e)}")
            return self._create_fallback_prediction()

    def _calculate_eco_points(self, waste_type: str, confidence: float) -> int:
        """
        Calculate eco points based on waste type and model confidence

        Args:
            waste_type: Type of waste
            confidence: Model confidence (0-1)

        Returns:
            Calculated eco points
        """
        base_score = self.harm_scores.get(waste_type.lower(), {}).get('harm_score', 5.0)
        confidence_multiplier = 0.5 + (confidence * 0.5)  # Range: 0.5 to 1.0
        eco_points = int(base_score * confidence_multiplier * config.gamification.points_multiplier)

        return max(1, eco_points)  # Ensure minimum of 1 point

    def _create_fallback_prediction(self) -> Dict[str, Any]:
        """Create a fallback prediction when model fails"""
        return {
            'category': 'unknown',
            'confidence': 0.5,
            'harm_info': self.harm_scores['unknown'],
            'eco_points': 1,
            'success': False,
            'fallback': True
        }

    def get_advice(self, waste_type: str, lang: str = "en") -> Optional[str]:
        """
        Get advice for handling a specific waste type

        Args:
            waste_type: Type of waste
            lang: Language code (default: 'en')

        Returns:
            Advice string or None
        """
        info = self.harm_scores.get(waste_type.lower())
        if not info:
            return None

        if lang == "es":
            return info.get("advice_es", info.get("advice"))
        return info.get("advice")

    def get_recycling_tips(self, waste_type: str) -> Optional[str]:
        """
        Get recycling tips for a specific waste type

        Args:
            waste_type: Type of waste

        Returns:
            Recycling tips string or None
        """
        info = self.harm_scores.get(waste_type.lower())
        return info.get("recycling_tips") if info else None

# Singleton instance for convenience
_waste_classifier = None

def get_waste_classifier() -> WasteClassifier:
    """Get the singleton waste classifier instance"""
    global _waste_classifier
    if _waste_classifier is None:
        _waste_classifier = WasteClassifier()
    return _waste_classifier
