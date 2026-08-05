import pandas as pd

from src.backtesting.portfolio import (
    track_portfolio,
)

def test_track_portfolio():

    prices = pd.Series(
        [100, 105, 102, 108]
    )

    signals = pd.Series(
        [
            "BUY",
            "SELL",
            "BUY",
            "SELL",
        ]
    )

    portfolio = track_portfolio(
        prices,
        signals,
    )

    assert isinstance(
        portfolio,
        pd.DataFrame,
    )

    assert len(portfolio) == 4

    assert "Cash" in portfolio.columns
    assert "Shares" in portfolio.columns
    assert "Portfolio Value" in portfolio.columns

    assert portfolio.iloc[-1]["Shares"] == 0

    assert portfolio.iloc[-1]["Portfolio Value"] > 10000

    