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