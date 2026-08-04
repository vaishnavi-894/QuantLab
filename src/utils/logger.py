"""
Logging Manager
Purpose-Provide a centralized logger for the QuantLab application.
Responsibilities:
- Configure application logging.
- Create log files.
- Write logs to both terminal and file.

This module should never
- download data
- perform calculations
- train models
"""
from pathlib import Path
import logging

BASE_DIR = Path(__file__).resolve().parents[2]

LOG_DIR = BASE_DIR / "logs"

LOG_FILE = LOG_DIR / "application.log"

def setup_logger():
    """
    Configure the application logger.
    Returns-logging.Logger
    """
    
    logger = logging.getLogger("QuantLab")
    logger.setLevel(logging.INFO)
     # Create logs directory if it does not exist.
    if logger.hasHandlers():
        return logger
    # Create logs directory if it does not exist.
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    # File handler
    file_handler = logging.FileHandler(LOG_FILE)

    # Console handler
    console_handler = logging.StreamHandler()

    # Common log format
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger
    