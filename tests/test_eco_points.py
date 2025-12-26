import unittest
from src.utils.model import calculate_eco_points

class TestEcoPoints(unittest.TestCase):
    def test_calculate_eco_points(self):
        # Test with known waste type and confidence
        points = calculate_eco_points('plastic', 0.8)
        self.assertIsInstance(points, int)
        self.assertGreater(points, 0)

    def test_unknown_waste_type(self):
        points = calculate_eco_points('unknown_type', 0.5)
        self.assertIsInstance(points, int)
        self.assertGreaterEqual(points, 0)

if __name__ == '__main__':
    unittest.main()
