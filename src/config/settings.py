"""
Configuration settings for Waste Segregation AI
Uses environment variables with sensible defaults
"""

import os
from typing import List, Dict, Any
from dataclasses import dataclass
from pathlib import Path

@dataclass
class AppConfig:
    """Application configuration"""
    flask_env: str = "production"
    secret_key: str = "dev-secret-key"  # Override in production!
    debug: bool = False

@dataclass
class ModelConfig:
    """ML Model configuration"""
    model_path: str = "models/best.pt"
    confidence_threshold: float = 0.5

@dataclass
class UploadConfig:
    """File upload configuration"""
    upload_folder: str = "static/uploads"
    allowed_extensions: List[str] = ["png", "jpg", "jpeg", "gif"]
    max_file_size: int = 10 * 1024 * 1024  # 10MB

@dataclass
class GamificationConfig:
    """Gamification system configuration"""
    points_multiplier: float = 1.5
    badge_unlock_chance: float = 0.2
    streak_bonus: float = 1.2

@dataclass
class Config:
    """Main configuration container"""
    app: AppConfig
    model: ModelConfig
    upload: UploadConfig
    gamification: GamificationConfig

def load_config() -> Config:
    """
    Load configuration from environment variables
    with sensible defaults for development
    """
    # Load from environment variables or use defaults
    app_config = AppConfig(
        flask_env=os.getenv("FLASK_ENV", "development"),
        secret_key=os.getenv("SECRET_KEY", "dev-secret-key"),
        debug=os.getenv("DEBUG", "false").lower() == "true"
    )

    model_config = ModelConfig(
        model_path=os.getenv("MODEL_PATH", "models/best.pt"),
        confidence_threshold=float(os.getenv("CONFIDENCE_THRESHOLD", "0.5"))
    )

    upload_config = UploadConfig(
        upload_folder=os.getenv("UPLOAD_FOLDER", "static/uploads"),
        allowed_extensions=os.getenv("ALLOWED_EXTENSIONS", "png,jpg,jpeg,gif").split(","),
        max_file_size=int(os.getenv("MAX_FILE_SIZE", "10485760"))  # 10MB default
    )

    gamification_config = GamificationConfig(
        points_multiplier=float(os.getenv("POINTS_MULTIPLIER", "1.5")),
        badge_unlock_chance=float(os.getenv("BADGE_UNLOCK_CHANCE", "0.2")),
        streak_bonus=float(os.getenv("STREAK_BONUS", "1.2"))
    )

    return Config(
        app=app_config,
        model=model_config,
        upload=upload_config,
        gamification=gamification_config
    )

# Global config instance
config = load_config()
