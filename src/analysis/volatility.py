"""
Volatility Analysis
Purpose - Analyze the volatility of stock returns.
Responsibilities :
- Rolling volatility
- Annualized volatility
- Volatility statistics

This module should never
- modify input data
- train models
- create plots
"""
import pandas as pd
import numpy as np

def calculate_rolling_volatility(
    daily_returns: pd.Series,
    window: int = 20,
) -> pd.Series:
    # Step 1 - Calculate rolling standard deviation.
    # Step 2 - Return rolling volatility.
    rolling_volatility = (
    daily_returns
    .rolling(window=window)
    .std()
)

    return rolling_volatility

def calculate_annualized_volatility(
    daily_returns: pd.Series,
) -> float:
    """
    Calculate annualized volatility.
    Parameters - daily_returns : pd.Series
    Daily percentage returns.
    Returns - float
    Annualized volatility.
    """
    # Step 1 - Calculate daily standard deviation.
    # 2 - Multiply by sqrt(252).
    # 3 - Return annualized volatility.

    daily_std = daily_returns.std()

    annualized_volatility = (
        daily_std
        * (252 ** 0.5)
    )

    return annualized_volatility