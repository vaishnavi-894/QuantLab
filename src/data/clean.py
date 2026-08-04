"""
Market Data Cleaner

Purpose - Clean validated market data before feature engineering.
Responsibilities:
- Sort chronological order.
- Handle missing values.
- Remove duplicate rows.
- Normalize data types.

This module should never
- download data
- validate data
- train machine learning models
- create trading signals
"""
import pandas as pd
def clean_market_data(data: pd.DataFrame) -> pd.DataFrame:
    """
    Clean validated market data.
    Parameters - data : pd.DataFrame
    Returns - pd.DataFrame,Cleaned market data.
    """
    cleaned_data = data.copy()
    cleaned_data.sort_index(inplace=True)
    cleaned_data.drop_duplicates(inplace=True)
    cleaned_data = cleaned_data[
    ~cleaned_data.index.duplicated(keep="first")
    ]
    missing_rows = cleaned_data.isnull().any(axis=1).sum()
    total_rows = len(cleaned_data)
    missing_percentage = (
    missing_rows / total_rows
    ) * 100

    if missing_percentage < 1:
        cleaned_data.dropna(inplace=True)
    else:
        raise ValueError(
            "Too many missing values detected."
        )

    return cleaned_data