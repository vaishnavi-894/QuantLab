"""
Trend Features
Purpose - Generate trend-based technical indicators.
Responsibilities :
- Simple Moving Average (SMA)
- Exponential Moving Average (EMA)

This module should never
- modify input data
- train machine learning models
- create plots
"""
import pandas as pd

def calculate_sma(
    data: pd.DataFrame,
    window: int = 20,
) -> pd.Series:
    # Step 1 - Extract Close prices.
    # Step 2 - Calculate rolling mean.
    # Step 3 - Return SMA.
    close = data["Close"]

    sma = close.rolling(window=window).mean()

    return sma

def calculate_ema(
    data: pd.DataFrame,
    span: int = 20,
) -> pd.Series:
    """
    Calculate Exponential Moving Average (EMA).
    Parameters - data : pd.DataFrame (Historical stock prices.)
    span : int
    EMA period.
    Returns - pd.Series
    """
    close = data["Close"]

    ema = close.ewm(
        span=span,
        adjust=False
    ).mean()

    return ema