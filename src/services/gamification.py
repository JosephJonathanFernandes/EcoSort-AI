"""
Gamification service for Waste Segregation AI
Handles points, badges, leaderboard, and user progress
"""

from typing import Dict, List, Optional, Any
import random
from dataclasses import dataclass
from datetime import datetime

from src.config.settings import config
from src.utils.logging import logger

@dataclass
class UserData:
    """User data structure"""
    username: str
    eco_points: int = 0
    rank: int = 0
    harm_avoided: str = "0 kg CO2"
    streak: int = 0
    badges_unlocked: int = 0

@dataclass
class Badge:
    """Badge data structure"""
    id: int
    name: str
    description: str
    unlocked: bool = False
    progress: int = 0

@dataclass
class LeaderboardEntry:
    """Leaderboard entry"""
    rank: int
    username: str
    points: int
    badges: int

class GamificationService:
    """
    Gamification service for tracking user progress and achievements
    """

    def __init__(self):
        """Initialize gamification service"""
        self.users: Dict[str, UserData] = {}
        self.badges: List[Badge] = self._initialize_badges()
        self.leaderboard: List[LeaderboardEntry] = []

        # Initialize with some mock data for demo
        self._initialize_mock_data()

    def _initialize_badges(self) -> List[Badge]:
        """Initialize available badges"""
        return [
            Badge(1, "Plastic Pioneer", "Recycled 10 plastic items"),
            Badge(2, "Paper Protector", "Recycled 15 paper items"),
            Badge(3, "Glass Guardian", "Recycled 5 glass items"),
            Badge(4, "Metal Master", "Recycled 8 metal items"),
            Badge(5, "Compost Champion", "Composted 20 organic items"),
            Badge(6, "E-Waste Eliminator", "Properly disposed of 3 electronic items"),
            Badge(7, "Streak Superstar", "Maintained a 14-day recycling streak"),
            Badge(8, "Eco Influencer", "Referred 5 friends to the platform")
        ]

    def _initialize_mock_data(self) -> None:
        """Initialize with mock data for demonstration"""
        # Mock users
        mock_users = [
            UserData("green_warrior", 520, 1, "25.3 kg CO2", 14, 8),
            UserData("eco_master", 480, 2, "22.1 kg CO2", 12, 7),
            UserData("planet_saver", 450, 3, "20.8 kg CO2", 10, 6),
            UserData("recycle_hero", 400, 4, "18.5 kg CO2", 8, 5),
            UserData("eco_user", 350, 5, "12.5 kg CO2", 7, 4),
            UserData("earth_friend", 300, 6, "10.2 kg CO2", 6, 3),
            UserData("waste_reducer", 250, 7, "8.9 kg CO2", 5, 3),
            UserData("green_beginner", 200, 8, "6.4 kg CO2", 4, 2),
            UserData("eco_newbie", 150, 9, "4.1 kg CO2", 3, 1),
            UserData("starter_recycler", 100, 10, "2.8 kg CO2", 2, 1)
        ]

        for user in mock_users:
            self.users[user.username] = user

        # Update badges for mock users
        for i, user in enumerate(mock_users):
            for j in range(min(i + 1, len(self.badges))):
                if j < 4:  # First 4 users get all badges
                    self.badges[j].unlocked = True
                    self.badges[j].progress = 100
                elif j < 6:  # Next 2 users get some badges
                    self.badges[j].unlocked = True
                    self.badges[j].progress = 100

        # Initialize leaderboard
        self._update_leaderboard()

    def get_user_data(self, username: str) -> UserData:
        """
        Get user data by username

        Args:
            username: Username to look up

        Returns:
            UserData object
        """
        if username not in self.users:
            self.users[username] = UserData(username)
        return self.users[username]

    def add_eco_points(self, username: str, points: int, waste_type: str) -> Dict[str, Any]:
        """
        Add eco points to a user and check for badge unlocks

        Args:
            username: Username
            points: Points to add
            waste_type: Type of waste recycled

        Returns:
            Dictionary with updated user data and badge info
        """
        user = self.get_user_data(username)

        # Add points
        user.eco_points += points

        # Update streak (simplified)
        user.streak = min(user.streak + 1, 30)  # Max 30-day streak

        # Check for badge unlocks
        badge_unlocked = self._check_badge_unlocks(user, waste_type)

        # Update leaderboard
        self._update_leaderboard()

        return {
            'user': user,
            'badge_unlocked': badge_unlocked,
            'new_points': user.eco_points
        }

    def _check_badge_unlocks(self, user: UserData, waste_type: str) -> Optional[str]:
        """
        Check if user qualifies for any badge unlocks

        Args:
            user: User data
            waste_type: Type of waste recycled

        Returns:
            Name of unlocked badge or None
        """
        # Random chance to unlock a badge (configurable)
        if random.random() < config.gamification.badge_unlock_chance:
            for badge in self.badges:
                if not badge.unlocked:
                    # Simulate progress based on waste type
                    if waste_type.lower() in badge.name.lower():
                        badge.progress = min(badge.progress + 20, 100)

                    # Unlock if progress is complete
                    if badge.progress >= 100:
                        badge.unlocked = True
                        user.badges_unlocked += 1
                        logger.info(f"User {user.username} unlocked badge: {badge.name}")
                        return badge.name

        return None

    def _update_leaderboard(self) -> None:
        """Update the leaderboard based on current user data"""
        # Sort users by points (descending)
        sorted_users = sorted(
            self.users.values(),
            key=lambda x: x.eco_points,
            reverse=True
        )

        # Create leaderboard entries
        self.leaderboard = []
        for rank, user in enumerate(sorted_users[:10], 1):  # Top 10
            self.leaderboard.append(
                LeaderboardEntry(
                    rank=rank,
                    username=user.username,
                    points=user.eco_points,
                    badges=user.badges_unlocked
                )
            )

    def get_leaderboard(self) -> List[LeaderboardEntry]:
        """
        Get the current leaderboard

        Returns:
            List of leaderboard entries
        """
        return self.leaderboard

    def get_badges(self) -> List[Badge]:
        """
        Get all available badges

        Returns:
            List of badge objects
        """
        return self.badges

    def get_user_rank(self, username: str) -> int:
        """
        Get user's current rank

        Args:
            username: Username to look up

        Returns:
            User's rank (1-based)
        """
        user = self.get_user_data(username)
        return user.rank

    def reset_streak(self, username: str) -> None:
        """
        Reset user's streak

        Args:
            username: Username
        """
        if username in self.users:
            self.users[username].streak = 0

# Singleton instance
_gamification_service = None

def get_gamification_service() -> GamificationService:
    """Get the singleton gamification service instance"""
    global _gamification_service
    if _gamification_service is None:
        _gamification_service = GamificationService()
    return _gamification_service
