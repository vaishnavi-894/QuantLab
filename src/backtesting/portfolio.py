"""
Portfolio Tracking
Purpose - Track portfolio performance throughout the backtest.
Responsibilities :
- Track cash
- Track shares
- Track portfolio value
- Record daily portfolio history

This module should never
- train models
- generate predictions
- calculate performance metrics
"""

import pandas as pd

def track_portfolio(
    prices: pd.Series,
    signals: pd.Series,
    initial_cash: float = 10000,
) -> pd.DataFrame:
    """
    Track portfolio over time.

    Parameters
    prices : pd.Series
        Daily closing prices.

    signals : pd.Series
        BUY / SELL signals.

    initial_cash : float
        Starting capital.

    Returns
    pd.DataFrame
        Daily portfolio history.
    """
    

    cash = initial_cash
    shares = 0

    history = []

    for price, signal in zip(prices, signals):

        if signal == "BUY" and cash >= price:

            cash -= price
            shares += 1

        elif signal == "SELL" and shares > 0:

            cash += shares * price
            shares = 0

        portfolio_value = cash + shares * price

        history.append(
            {
                "Price": price,
                "Signal": signal,
                "Cash": cash,
                "Shares": shares,
                "Portfolio Value": portfolio_value,
            }
        )
    return pd.DataFrame(history)