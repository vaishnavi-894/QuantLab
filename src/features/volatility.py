"""
Volatility Features
Purpose - Generate volatility-based technical indicators.
Responsibilities :
- Bollinger Bands

This module should never
- modify input data
- train machine learning models
- create plots
"""
import pandas as pd

def calculate_bollinger_middle_band(
    data: pd.DataFrame,
    window: int = 20,
) -> pd.Series:
    # Step 1 - Extract Close prices.
    # Step 2 - Calculate rolling mean.
    # Step 3 - Return middle band.
    close = data["Close"]

    middle_band = (
        close
        .rolling(window=window)
        .mean()
    )

    return middle_band

def calculate_bollinger_upper_band(
    data: pd.DataFrame,
    window: int = 20,
) -> pd.Series:
    """
    Calculate Bollinger Upper Band.
    Parameters
    data : pd.DataFrame
    Historical market data.
    window : int
    Rolling window size.
    Returns - pd.Series
    Bollinger Upper Band.
    """

    # Step 1 - Extract Close prices.
    # 2 - Calculate rolling mean.
    # 3 - Calculate rolling standard deviation.
    # 4 - Compute upper band.
    # 5 - Return upper band.

    close = data["Close"]

    rolling_mean = (
        close
        .rolling(window=window)
        .mean()
    )

    rolling_std = (
        close
        .rolling(window=window)
        .std()
    )

    upper_band = (
        rolling_mean
        + (2 * rolling_std)
    )

    return upper_band

def calculate_bollinger_lower_band(
    data: pd.DataFrame,
    window: int = 20,
) -> pd.Series:
    """
    
    """
    # Step 1 - Extract Close prices.
    # Step 2 - Calculate rolling mean.
    # Step 3 - Calculate rolling standard deviation.
    # Step 4 - Compute lower band.
    # Step 5 - Return lower band.

    close = data["Close"]

    rolling_mean = (
        close
        .rolling(window=window)
        .mean()
    )

    rolling_std = (
        close
        .rolling(window=window)
        .std()
    )

    lower_band = (
        rolling_mean
        - (2 * rolling_std)
    )

    return lower_band