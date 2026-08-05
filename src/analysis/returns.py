"""
Returns Analysis
Purpose - Generate return-based features and statistics from historical prices.
Responsibilities -
- Daily returns
- Log returns
- Cumulative returns
- Return statistics
"""
import pandas as pd
import numpy as np

def calculate_daily_returns(
    data: pd.DataFrame,
) -> pd.Series:
    # Step 1 - Extract Close prices.
    # 2 - Compute percentage change.
    # 3 - Remove the first NaN..
    # 4 - Return daily returns.
    close = data["Close"]

    daily_returns = close.pct_change()

    daily_returns = daily_returns.dropna()

    return daily_returns

def calculate_log_returns(
    data: pd.DataFrame,
) -> pd.Series:
    """Calculate logarithmic returns.
        Parameters - data : pd.DataFrame(Historical stock data.)
        Returns - pd.Series (Daily logarithmic returns.)
    """
    # Step 1 - Extract Close prices.
    # 2 - Shift Close prices by one day.
    # 3 - Compute logarithmic returns.
    # 4 - Remove missing values.
    # 5 - Return log returns.

    close = data["Close"]

    log_returns = np.log(
    close / close.shift(1)
)

    log_returns = log_returns.dropna()

    return log_returns