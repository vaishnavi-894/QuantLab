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