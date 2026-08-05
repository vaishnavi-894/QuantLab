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

def calculate_cumulative_returns(
    daily_returns: pd.Series,
) -> pd.Series:
    """Calculate cumulative compounded returns.
    Parameters - daily_returns : pd.Series
    Daily percentage returns.
    Returns - pd.Series
    Cumulative returns.
    """
    # Step 1 - Add 1 to every daily return.
    # 2 - Compute cumulative product.
    # 3 - Subtract 1.
    # 4 - Return cumulative returns.
    cumulative_returns = (
    1 + daily_returns
).cumprod() - 1

    return cumulative_returns

def generate_return_statistics(
    daily_returns: pd.Series,
) -> dict:
    
    # Step 1 - Compute mean return.
    # 2 - Compute median return.
    # 3 - Compute standard deviation.
    # 4 - Compute best day.
    # 5 - Compute worst day.
    # 6 - Count positive days.
    # 7 - Count negative days.
    # 8 - Return dictionary.

    mean_return = daily_returns.mean()

    median_return = daily_returns.median()

    std_return = daily_returns.std()

    best_day = daily_returns.max()

    worst_day = daily_returns.min()

    positive_days = (daily_returns > 0).sum()

    negative_days = (daily_returns < 0).sum()

    return {
    "mean_return": mean_return,
    "median_return": median_return,
    "std_return": std_return,
    "best_day": best_day,
    "worst_day": worst_day,
    "positive_days": positive_days,
    "negative_days": negative_days,
}