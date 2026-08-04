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
from src.data.validate import validate_market_data

BASE_DIR = Path(__file__).resolve().parents[2]

RAW_DATA_DIR = BASE_DIR / "data" / "raw"

def download_stock_data(
    ticker: str,
    start_date: str,
    end_date: str | None,
    interval: str
) -> pd.DataFrame:
    data = yf.download(
    ticker,
    start=start_date,
    end=end_date,
    interval=interval,
    progress=False
)
    if data.empty:
        raise ValueError(
        f"No market data found for ticker '{ticker}'."
    )

    return data

def save_raw_data():
    pass


def generate_metadata():
    pass


def main():
    #load proj config
    config = load_config()
    #initialise logger
    logger = setup_logger()
    #Read configuration values
    ticker = config["data"]["ticker"]
    start_date = config["data"]["start_date"]
    end_date = config["data"]["end_date"]
    interval = config["data"]["interval"]

    logger.info(f"Starting download for {ticker}...")

    data = download_stock_data(
        ticker=ticker,
        start_date=start_date,
        end_date=end_date,
        interval=interval,
    )

    logger.info(f"Downloaded {len(data)} rows.")
    #validate downloaded dataset
    if not validate_market_data(data):
        logger.error("Market data validation failed.")
        raise ValueError("Downloaded market data is invalid.")

    logger.info("Market data validation passed.")

    csv_path = save_raw_data(
        data=data,
        ticker=ticker,
    )

    logger.info(f"Raw data saved to {csv_path}")

    generate_metadata(
        ticker=ticker,
        rows=len(data),
        interval=interval,
    )

    logger.info("Metadata generated successfully.")

    logger.info("Data ingestion pipeline completed successfully.")