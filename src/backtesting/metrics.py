"""
Backtesting Metrics

Purpose - Calculate portfolio performance metrics.
Responsibilities :
- Total Return
- Daily Return
- Cumulative Return
- Sharpe Ratio
- Maximum Drawdown

This module should never
- execute trades
- train models
"""

import pandas as pd
import numpy as np

def calculate_total_return(
    portfolio: pd.DataFrame,
) -> float:
    """
    Calculate total portfolio return.
    """
    initial_value = portfolio.iloc[0]["Portfolio Value"]

    final_value = portfolio.iloc[-1]["Portfolio Value"]

    total_return = (
        final_value - initial_value
    ) / initial_value

    return total_return

def calculate_daily_returns(
    portfolio: pd.DataFrame,
) -> pd.Series:
    """
    Calculate daily portfolio returns.
    """

    daily_returns = (
        portfolio["Portfolio Value"]
        .pct_change()
        .fillna(0)
    )

    return daily_returns


def calculate_cumulative_returns(
    portfolio: pd.DataFrame,
) -> pd.Series:
    """
    Calculate cumulative portfolio returns.
    """

    daily_returns = calculate_daily_returns(
        portfolio
    )

    cumulative_returns = (
        1 + daily_returns
    ).cumprod() - 1

    return cumulative_returns


def calculate_max_drawdown(
    portfolio: pd.DataFrame,
) -> float:
    """
    Calculate maximum drawdown.
    """

    portfolio_values = portfolio[
        "Portfolio Value"
    ]

    running_max = portfolio_values.cummax()

    drawdown = (
        portfolio_values - running_max
    ) / running_max

    return drawdown.min()


def calculate_sharpe_ratio(
    portfolio: pd.DataFrame,
    risk_free_rate: float = 0.0,
) -> float:
    """
    Calculate Sharpe Ratio.
    """

    daily_returns = calculate_daily_returns(
        portfolio
    )

    excess_returns = (
        daily_returns - risk_free_rate / 252
    )

    volatility = excess_returns.std()

    if volatility == 0:
        return 0.0

    sharpe_ratio = (
        np.sqrt(252)
        * excess_returns.mean()
        / volatility
    )

    return sharpe_ratio


def calculate_win_rate(
    portfolio: pd.DataFrame,
) -> float:
    """
    Calculate percentage of profitable days.
    """

    daily_returns = calculate_daily_returns(
        portfolio
    )

    wins = (daily_returns > 0).sum()

    total_days = len(daily_returns)

    return wins / total_days


def evaluate_backtest(
    portfolio: pd.DataFrame,
) -> dict:
    """
    Evaluate complete backtest performance.
    """

    metrics = {
        "total_return":
            calculate_total_return(
                portfolio
            ),

        "max_drawdown":
            calculate_max_drawdown(
                portfolio
            ),

        "sharpe_ratio":
            calculate_sharpe_ratio(
                portfolio
            ),

        "win_rate":
            calculate_win_rate(
                portfolio
            ),
    }

    return metrics