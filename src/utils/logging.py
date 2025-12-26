"""
Logging and error handling utilities
"""

import logging
import sys
from typing import Optional, Any
from datetime import datetime
import traceback

def setup_logging(log_level: str = "INFO", log_file: Optional[str] = None) -> logging.Logger:
    """
    Configure logging for the application

    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Optional file path for log output

    Returns:
        Configured logger instance
    """
    logger = logging.getLogger("waste_ai")
    logger.setLevel(getattr(logging, log_level.upper(), logging.INFO))

    # Clear existing handlers
    logger.handlers.clear()

    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    # Add console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # Add file handler if specified
    if log_file:
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger

class WasteAIError(Exception):
    """Base exception for Waste Segregation AI"""
    def __init__(self, message: str, original_exception: Optional[Exception] = None):
        self.message = message
        self.original_exception = original_exception
        super().__init__(message)

class ModelError(WasteAIError):
    """Model-related errors"""
    pass

class ValidationError(WasteAIError):
    """Input validation errors"""
    pass

class FileUploadError(WasteAIError):
    """File upload errors"""
    pass

def log_error(logger: logging.Logger, error: Exception, context: Optional[dict] = None) -> None:
    """
    Log an error with context information

    Args:
        logger: Logger instance
        error: Exception to log
        context: Additional context data
    """
    error_id = datetime.now().strftime("%Y%m%d%H%M%S%f")
    error_type = type(error).__name__

    logger.error(f"Error {error_id}: {error_type} - {str(error)}")

    if context:
        logger.error(f"Context: {context}")

    if logger.level <= logging.DEBUG:
        logger.debug(f"Traceback:\n{traceback.format_exc()}")

# Global logger instance
logger = setup_logging()

def get_logger() -> logging.Logger:
    """Get the configured logger instance"""
    return logger
