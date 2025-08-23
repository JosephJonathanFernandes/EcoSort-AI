#!/usr/bin/env python3
"""
Test script to verify YOLO model integration
"""

import os
import sys
from pathlib import Path

# Add the app directory to the Python path
sys.path.append(str(Path(__file__).parent / 'app'))

from app.utils.model import load_model, predict_waste, get_model, classify_image

def test_model_loading():
    """Test if the model can be loaded successfully"""
    try:
        print("Testing model loading...")
        model = load_model()
        print("✅ Model loaded successfully!")
        return True
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        return False

def test_classify_image_function():
    """Test the classify_image function specifically"""
    try:
        print("\nTesting classify_image function...")
        
        # Check if there are any sample images in the static/images folder
        sample_images = [
            'app/static/images/1.jpg',
            'app/static/images/WhatsApp Image 2025-08-21 at 16.36.20_5ba847ec.jpg',
            'app/static/images/WhatsApp Image 2025-08-21 at 16.36.20_d6f5174a.jpg',
            'app/static/images/WhatsApp Image 2025-08-21 at 16.36.20_f337b305.jpg'
        ]
        
        test_image = None
        for img_path in sample_images:
            if os.path.exists(img_path):
                test_image = img_path
                break
        
        if test_image:
            print(f"Using test image: {test_image}")
            model_path = os.path.join('app', 'model', 'best.pt')
            
            if os.path.exists(model_path):
                class_name = classify_image(model_path, test_image)
                print(f"✅ Classified as: {class_name}")
                return True
            else:
                print(f"⚠️  Model file not found at {model_path}")
                return False
        else:
            print("⚠️  No test images found. Skipping classification test.")
            return True
            
    except Exception as e:
        print(f"❌ Error in classification: {e}")
        return False

def test_model_prediction():
    """Test model prediction with a sample image"""
    try:
        print("\nTesting model prediction...")
        
        # Check if there are any sample images in the static/images folder
        sample_images = [
            'app/static/images/1.jpg',
            'app/static/images/WhatsApp Image 2025-08-21 at 16.36.20_5ba847ec.jpg',
            'app/static/images/WhatsApp Image 2025-08-21 at 16.36.20_d6f5174a.jpg',
            'app/static/images/WhatsApp Image 2025-08-21 at 16.36.20_f337b305.jpg'
        ]
        
        test_image = None
        for img_path in sample_images:
            if os.path.exists(img_path):
                test_image = img_path
                break
        
        if test_image:
            print(f"Using test image: {test_image}")
            result = predict_waste(test_image)
            print(f"✅ Prediction result: {result}")
            return True
        else:
            print("⚠️  No test images found. Skipping prediction test.")
            return True
            
    except Exception as e:
        print(f"❌ Error in prediction: {e}")
        return False

def test_model_instance():
    """Test the global model instance"""
    try:
        print("\nTesting global model instance...")
        model = get_model()
        print("✅ Global model instance works!")
        return True
    except Exception as e:
        print(f"❌ Error with global model instance: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Testing YOLO Model Integration")
    print("=" * 40)
    
    tests = [
        test_model_loading,
        test_classify_image_function,
        test_model_prediction,
        test_model_instance
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 40)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Model integration is working correctly.")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
