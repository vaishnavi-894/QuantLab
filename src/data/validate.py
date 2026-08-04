"""
Market Data Validator

Purpose - Validate downloaded market data before it enters the pipeline.
Responsibilities:
- Validate dataset structure.
- Validate required columns.
- Detect duplicate records.
- Detect missing essential values.

This module should never
- download data
- clean data
- train models
- save files
"""
import pandas as pd
REQUIRED_COLUMNS = [
    "Open",
    "High",
    "Low",
    "Close",
    "Volume",
]


def validate_market_data(data: pd.DataFrame) -> bool:
    """
    Parameters - data : pd.DataFrame
    Return - bool (True if dataset is valid.)
    """
    if data.empty:
        return False

    missing_columns = [
    column
    for column in REQUIRED_COLUMNS
    if column not in data.columns
    ]

    if missing_columns:
        return False

    if data.duplicated().any():
        return False

    if data.index.duplicated().any():
        return False

    if data[REQUIRED_COLUMNS].isnull().any().any():
        return False


    return True
    