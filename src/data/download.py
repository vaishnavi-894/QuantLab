"""
download.py

Purpose : Download historical stock market data from Yahoo Finance.

Responsibilities:
- Load project configuration.
- Initialize application logger.
- Download historical stock market data.
- Save raw market data.
- Generate metadata.

This module DOES NOT

- clean data
- engineer features
- train models
- create plots
"""

import pandas as pd
import yfinance as yf
from datetime import datetime
from pathlib import Path
from src.utils.config import load_config
from src.utils.logger import setup_logger

BASE_DIR = Path(__file__).resolve().parents[2]

RAW_DATA_DIR = BASE_DIR / "data" / "raw"

def download_stock_data():
    pass


def save_raw_data():
    pass


def generate_metadata():
    pass


def main():
    pass
