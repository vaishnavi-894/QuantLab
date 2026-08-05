import pandas as pd

from src.backtesting.strategy import (
    generate_signals,
)
def test_generate_signals():

    predictions = [
        1,
        0,
        1,
        1,
        0,
    ]

    signals = generate_signals(
        predictions
    )

    assert isinstance(
        signals,
        pd.Series,
    )

    assert list(signals) == [
        "BUY",
        "SELL",
        "BUY",
        "BUY",
        "SELL",
    ]