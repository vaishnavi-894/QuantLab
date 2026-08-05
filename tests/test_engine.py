import pandas as pd

from src.backtesting.engine import run_backtest

def test_run_backtest():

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

    result = run_backtest(
        prices,
        signals,
    )

    assert isinstance(result, dict)

    assert "cash" in result
    assert "shares" in result
    assert "portfolio_value" in result

    assert result["shares"] == 0

    assert result["portfolio_value"] > 10000