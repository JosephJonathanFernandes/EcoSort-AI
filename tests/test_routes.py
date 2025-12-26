import unittest
from src.web.routes import main as main_blueprint
from flask import Flask

class TestRoutes(unittest.TestCase):
    def setUp(self):
        self.app = Flask(__name__)
        self.app.register_blueprint(main_blueprint)
        self.client = self.app.test_client()

    def test_index_route(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'user', response.data)

    def test_upload_get(self):
        response = self.client.get('/upload')
        self.assertEqual(response.status_code, 200)

    def test_leaderboard(self):
        response = self.client.get('/leaderboard')
        self.assertEqual(response.status_code, 200)

    def test_badges(self):
        response = self.client.get('/badges')
        self.assertEqual(response.status_code, 200)

    def test_health(self):
        response = self.client.get('/health')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'healthy', response.data)

if __name__ == '__main__':
    unittest.main()
