import pandas as pd

from src.features.trend import (
    calculate_sma,
    calculate_ema,
)


def test_calculate_sma():
    """
    Test Simple Moving Average calculation.
    """

    data = pd.DataFrame(
        {
            "Close": [10, 20, 30, 40, 50]
        }
    )
    sma = calculate_sma(
        data,
        window=3,
    )

    assert isinstance(sma, pd.Series)

    assert pd.isna(sma.iloc[0])
    assert pd.isna(sma.iloc[1])

    assert sma.iloc[2] == 20
    assert sma.iloc[3] == 30
    assert sma.iloc[4] == 40

def test_calculate_ema():
    """
    Test Exponential Moving Average calculation.
    """

    data = pd.DataFrame(
        {
            "Close": [10, 20, 30, 40, 50]
        }
    )

    ema = calculate_ema(
        data,
        span=3,
    )

    assert isinstance(
        ema,
        pd.Series,
    )

    assert len(ema) == 5

    # EMA should not contain NaN values
    assert pd.notna(ema.iloc[0])

    # Since prices increase continuously,
    # EMA should also increase.
    assert ema.iloc[4] > ema.iloc[3]
    assert ema.iloc[3] > ema.iloc[2]