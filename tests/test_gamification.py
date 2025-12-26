"""
Unit tests for GamificationService
"""

import unittest
from unittest.mock import patch

# Add src to path for imports
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from src.services.gamification import GamificationService, UserData, Badge
from src.config.settings import config

class TestGamificationService(unittest.TestCase):
    """Test cases for GamificationService"""

    def setUp(self):
        """Set up test fixtures"""
        self.service = GamificationService()

    def test_initialization(self):
        """Test service initialization"""
        self.assertIsNotNone(self.service.users)
        self.assertIsNotNone(self.service.badges)
        self.assertIsNotNone(self.service.leaderboard)
        self.assertGreater(len(self.service.badges), 0)
        self.assertGreater(len(self.service.leaderboard), 0)

    def test_get_user_data(self):
        """Test user data retrieval"""
        # Test existing user
        user = self.service.get_user_data("eco_user")
        self.assertIsNotNone(user)
        self.assertEqual(user.username, "eco_user")
        self.assertGreater(user.eco_points, 0)

        # Test new user
        new_user = self.service.get_user_data("new_user")
        self.assertIsNotNone(new_user)
        self.assertEqual(new_user.username, "new_user")
        self.assertEqual(new_user.eco_points, 0)

    def test_add_eco_points(self):
        """Test adding eco points to user"""
        # Add points to existing user
        result = self.service.add_eco_points("eco_user", 50, "plastic")

        self.assertIsNotNone(result)
        self.assertGreater(result['new_points'], 350)  # Original points + 50
        self.assertIsNotNone(result['user'])

        # Check user data was updated
        user = self.service.get_user_data("eco_user")
        self.assertEqual(user.eco_points, result['new_points'])

    def test_badge_unlocking(self):
        """Test badge unlocking mechanism"""
        # Save original badge unlock chance
        original_chance = config.gamification.badge_unlock_chance

        try:
            # Force badge unlock by setting chance to 1.0
            config.gamification.badge_unlock_chance = 1.0

            # Add points with waste type that matches a badge
            result = self.service.add_eco_points("eco_user", 10, "plastic")

            # Should unlock a badge
            self.assertIsNotNone(result['badge_unlocked'])

            # Check badge was actually unlocked
            badges = self.service.get_badges()
            unlocked_badges = [b for b in badges if b.unlocked]
            self.assertGreater(len(unlocked_badges), 0)

        finally:
            # Restore original setting
            config.gamification.badge_unlock_chance = original_chance

    def test_leaderboard(self):
        """Test leaderboard functionality"""
        leaderboard = self.service.get_leaderboard()

        self.assertIsNotNone(leaderboard)
        self.assertGreater(len(leaderboard), 0)

        # Check leaderboard is sorted correctly
        for i in range(len(leaderboard) - 1):
            self.assertGreaterEqual(
                leaderboard[i].points,
                leaderboard[i + 1].points
            )

        # Check ranks are correct
        for i, entry in enumerate(leaderboard):
            self.assertEqual(entry.rank, i + 1)

    def test_streak_tracking(self):
        """Test user streak tracking"""
        # Get a user and reset their streak
        user = self.service.get_user_data("test_streak_user")
        self.service.reset_streak(user.username)
        self.assertEqual(user.streak, 0)

        # Add points multiple times to build streak
        for i in range(5):
            self.service.add_eco_points(user.username, 10, "paper")

        # Check streak was incremented (but capped at 30)
        updated_user = self.service.get_user_data(user.username)
        self.assertGreater(updated_user.streak, 0)
        self.assertLessEqual(updated_user.streak, 30)

    def test_badge_progress(self):
        """Test badge progress tracking"""
        # Get initial badge count
        initial_badges = self.service.get_badges()
        initial_unlocked = len([b for b in initial_badges if b.unlocked])

        # Add points multiple times
        for i in range(10):
            self.service.add_eco_points("eco_user", 5, "plastic")

        # Check if any new badges were unlocked
        final_badges = self.service.get_badges()
        final_unlocked = len([b for b in final_badges if b.unlocked])

        self.assertGreaterEqual(final_unlocked, initial_unlocked)

    def test_user_rank(self):
        """Test user rank calculation"""
        # Test with existing user
        rank = self.service.get_user_rank("eco_user")
        self.assertGreaterEqual(rank, 1)
        self.assertLessEqual(rank, 10)  # Should be in top 10

        # Test with new user (should be at bottom)
        new_user_rank = self.service.get_user_rank("new_user_with_no_points")
        self.assertGreater(new_user_rank, 10)  # Outside top 10

    def test_mock_data_consistency(self):
        """Test that mock data is consistent"""
        # Check that leaderboard matches user data
        leaderboard = self.service.get_leaderboard()
        users = self.service.users

        for entry in leaderboard:
            user = users.get(entry.username)
            self.assertIsNotNone(user)
            self.assertEqual(entry.points, user.eco_points)
            self.assertEqual(entry.badges, user.badges_unlocked)

if __name__ == '__main__':
    unittest.main()
