"""
Momentum Features
Purpose - Generate momentum-based technical indicators.
Responsibilities :
- Relative Strength Index (RSI)

This module should never
- modify input data
- train machine learning models
- create plots
"""
import pandas as pd
from ta.trend import MACD

from ta.momentum import RSIIndicator
def calculate_rsi(
    data: pd.DataFrame,
    window: int = 14,
) -> pd.Series:
    """
    Calculate Relative Strength Index (RSI).
    Parameters - data : pd.DataFrame
    Historical market data.
    window : int
    RSI lookback period.
    Returns - pd.Series
    RSI values.
    """
    # Step 1 - Extract Close prices.
    # Step 2 - Create RSI indicator.
    # Step 3 - Calculate RSI.
    # Step 4 - Return RSI values.
    close = data["Close"]

    rsi = RSIIndicator(
        close=close,
        window=window,
    ).rsi()

    return rsi

def calculate_macd(
    data: pd.DataFrame,
) -> pd.Series:
    close = data["Close"]

    macd = MACD(close=close)

    return macd.macd()

def calculate_signal_line(
    data: pd.DataFrame,
) -> pd.Series:
    close = data["Close"]

    macd_indicator = MACD(
        close=close
    )

    return macd_indicator.macd_signal()

def calculate_macd_histogram(
    data: pd.DataFrame,
) -> pd.Series:
    close = data["Close"]

    macd_indicator = MACD(close=close)

    return macd_indicator.macd_diff()
        
