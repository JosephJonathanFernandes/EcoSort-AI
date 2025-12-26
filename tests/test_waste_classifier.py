"""
Unit tests for WasteClassifier
"""

import os
import tempfile
import unittest
from unittest.mock import patch, MagicMock
from PIL import Image
import numpy as np

# Add src to path for imports
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from src.models.waste_classifier import WasteClassifier
from src.config.settings import config
from src.utils.logging import logger

class TestWasteClassifier(unittest.TestCase):
    """Test cases for WasteClassifier"""

    def setUp(self):
        """Set up test fixtures"""
        self.test_image_path = self._create_test_image()
        self.classifier = WasteClassifier()

    def tearDown(self):
        """Clean up test fixtures"""
        if os.path.exists(self.test_image_path):
            os.remove(self.test_image_path)

    def _create_test_image(self) -> str:
        """Create a test image file"""
        # Create a simple test image
        img = Image.new('RGB', (100, 100), color='red')
        temp_file = tempfile.NamedTemporaryFile(suffix='.jpg', delete=False)
        img.save(temp_file.name)
        return temp_file.name

    @patch('ultralytics.YOLO')
    def test_initialization(self, mock_yolo):
        """Test classifier initialization"""
        # Setup mock
        mock_model = MagicMock()
        mock_model.names = ['plastic', 'paper', 'glass']
        mock_yolo.return_value = mock_model

        classifier = WasteClassifier()
        self.assertIsNotNone(classifier.model)
        self.assertIsNotNone(classifier.harm_scores)
        self.assertGreater(len(classifier.harm_scores), 0)

    @patch('ultralytics.YOLO')
    def test_predict_success(self, mock_yolo):
        """Test successful prediction"""
        # Setup mock model
        mock_model = MagicMock()
        mock_model.names = ['plastic', 'paper', 'glass', 'metal']

        # Setup mock results
        mock_probs = MagicMock()
        mock_probs.top1 = 0  # plastic
        mock_probs.top1conf = 0.95

        mock_results = [MagicMock()]
        mock_results[0].probs = mock_probs

        mock_model.return_value = mock_results
        mock_yolo.return_value = mock_model

        # Test prediction
        result = self.classifier.predict(self.test_image_path)

        # Assertions
        self.assertTrue(result['success'])
        self.assertEqual(result['category'], 'plastic')
        self.assertEqual(result['confidence'], 0.95)
        self.assertGreater(result['eco_points'], 0)
        self.assertIsNotNone(result['harm_info'])

    @patch('ultralytics.YOLO')
    def test_predict_low_confidence(self, mock_yolo):
        """Test prediction with low confidence"""
        # Setup mock model
        mock_model = MagicMock()
        mock_model.names = ['plastic', 'paper']

        # Setup mock results with low confidence
        mock_probs = MagicMock()
        mock_probs.top1 = 0  # plastic
        mock_probs.top1conf = 0.3  # Below threshold

        mock_results = [MagicMock()]
        mock_results[0].probs = mock_probs

        mock_model.return_value = mock_results
        mock_yolo.return_value = mock_model

        # Test prediction
        result = self.classifier.predict(self.test_image_path)

        # Should fall back to default prediction
        self.assertFalse(result['success'])
        self.assertEqual(result['category'], 'unknown')
        self.assertEqual(result['confidence'], 0.5)

    def test_predict_file_not_found(self):
        """Test prediction with non-existent file"""
        result = self.classifier.predict("non_existent_file.jpg")

        self.assertFalse(result['success'])
        self.assertEqual(result['category'], 'unknown')

    def test_calculate_eco_points(self):
        """Test eco points calculation"""
        # Test with high confidence
        points_high = self.classifier._calculate_eco_points('plastic', 0.9)
        self.assertGreater(points_high, 10)

        # Test with low confidence
        points_low = self.classifier._calculate_eco_points('plastic', 0.5)
        self.assertGreaterEqual(points_low, 1)
        self.assertLess(points_low, points_high)

        # Test with unknown type
        points_unknown = self.classifier._calculate_eco_points('unknown', 0.8)
        self.assertGreaterEqual(points_unknown, 1)

    def test_get_advice(self):
        """Test advice retrieval"""
        advice = self.classifier.get_advice('plastic')
        self.assertIsNotNone(advice)
        self.assertIsInstance(advice, str)
        self.assertGreater(len(advice), 0)

        # Test unknown type
        advice_unknown = self.classifier.get_advice('nonexistent')
        self.assertIsNone(advice_unknown)

    def test_get_recycling_tips(self):
        """Test recycling tips retrieval"""
        tips = self.classifier.get_recycling_tips('glass')
        self.assertIsNotNone(tips)
        self.assertIsInstance(tips, str)

        # Test unknown type
        tips_unknown = self.classifier.get_recycling_tips('nonexistent')
        self.assertIsNone(tips_unknown)

    def test_harm_scores_loading(self):
        """Test harm scores loading"""
        self.assertIsNotNone(self.classifier.harm_scores)
        self.assertGreater(len(self.classifier.harm_scores), 5)

        # Check default scores exist
        expected_types = ['plastic', 'paper', 'glass', 'metal', 'organic']
        for waste_type in expected_types:
            self.assertIn(waste_type, self.classifier.harm_scores)

    @patch('src.models.waste_classifier.YOLO')
    def test_model_loading_error(self, mock_yolo):
        """Test model loading error handling"""
        # Force model loading error
        mock_yolo.side_effect = Exception("Model load error")

        with self.assertRaises(Exception):
            WasteClassifier(model_path="invalid_path.pt")

if __name__ == '__main__':
    unittest.main()
