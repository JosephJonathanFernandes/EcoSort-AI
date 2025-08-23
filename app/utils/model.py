import json
import os
from ultralytics import YOLO
import torch


# Initialize the YOLO model
def load_model():
    """Load the YOLO model from the app/model directory"""
    model_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'model', 'best.pt')
    if os.path.exists(model_path):
        return YOLO(model_path)
    else:
        raise FileNotFoundError(f"Model file not found at {model_path}")

# Global model instance
_model = None

def get_model():
    """Get or create the model instance"""
    global _model
    if _model is None:
        _model = load_model()
    return _model

def classify_image(model_path: str, image_path: str) -> str:
    """
    Classify image using YOLO model and return class name
    Based on the user's working code
    """
    model = YOLO(model_path)
    
    # Run inference
    results = model(image_path)
    
    # Get top-1 prediction
    probs = results[0].probs  # class probabilities
    class_id = int(probs.top1)  # best class index
    class_name = model.names[class_id]  # class label
    
    return class_name

def predict_waste(image_path):
    """
    Predict waste type using YOLO model
    
    Args:
        image_path (str): Path to the image file
        
    Returns:
        dict: Prediction results with category, confidence, and other info
    """
    try:
        model = get_model()
        model_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'model', 'best.pt')
        
        # Use the user's classification approach
        class_name = classify_image(model_path, image_path)
        
        # Get confidence from the model results
        results = model(image_path)
        probs = results[0].probs
        confidence = float(probs.top1conf)  # confidence of top prediction
        class_id = int(probs.top1)
        
        return {
            'category': class_name,
            'confidence': confidence,
            'class_id': class_id,
            'success': True
        }
        
    except Exception as e:
        print(f"Error in model prediction: {str(e)}")
        return {
            'category': 'error',
            'confidence': 0.0,
            'class_id': -1,
            'success': False,
            'error': str(e)
        }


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

def calculate_eco_points(waste_type, confidence):
    """Calculate eco points based on waste type and model confidence"""
    harm_scores = {
        'plastic': 8.5,
        'paper': 4.2,
        'glass': 6.8,
        'metal': 9.1,
        'cardboard': 3.5,
        'organic': 2.0,
        'electronic': 12.0,
        'textile': 5.5,
        'other': 6.0,
        'unknown': 5.0
    }
    
    base_score = harm_scores.get(waste_type.lower(), 5.0)
    # Adjust score based on confidence
    confidence_multiplier = 0.5 + (confidence * 0.5)  # Range: 0.5 to 1.0
    eco_points = int(base_score * confidence_multiplier * 1.5)
    
    return eco_points
