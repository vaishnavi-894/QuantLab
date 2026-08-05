import pandas as pd
from src.features.momentum import (
    calculate_rsi,
    calculate_macd,
    calculate_signal_line,
    calculate_macd_histogram,
)
def test_calculate_rsi():
    """
    Test RSI calculation.
    """
    data = pd.DataFrame(
        {
            "Close": [
                100,
                101,
                102,
                103,
                104,
                105,
                106,
                107,
                108,
                109,
                110,
                111,
                112,
                113,
                114,
            ]
        }
    )

    rsi = calculate_rsi(
        data,
        window=14,
    )
    assert isinstance(rsi, pd.Series)

    assert len(rsi) == len(data)

    # First values require a full window
    assert pd.isna(rsi.iloc[0])

    # Final RSI should exist
    assert pd.notna(rsi.iloc[-1])

    # RSI values should stay between 0 and 100
    assert 0 <= rsi.iloc[-1] <= 100

def test_calculate_macd():

    data = pd.DataFrame(
        {
            "Close": range(100, 150)
        }
    )

    macd = calculate_macd(data)

    assert isinstance(macd, pd.Series)

    assert len(macd) == len(data)

    assert pd.notna(macd.iloc[-1])

def test_calculate_signal_line():
    """
    Test MACD Signal Line calculation.
    """

    # -------------------------
    # Arrange
    # -------------------------
    data = pd.DataFrame(
        {
            "Close": range(100, 150)
        }
    )

    # -------------------------
    # Act
    # -------------------------
    signal = calculate_signal_line(data)

    # -------------------------
    # Assert
    # -------------------------
    assert isinstance(signal, pd.Series)

    assert len(signal) == len(data)

    assert pd.notna(signal.iloc[-1])

def test_calculate_macd_histogram():
    """
    Test MACD Histogram calculation.
    """
    data = pd.DataFrame(
        {
            "Close": range(100, 150)
        }
    )

    histogram = calculate_macd_histogram(
        data
    )

    assert isinstance(
        histogram,
        pd.Series,
    )

    assert len(histogram) == len(data)

    assert pd.notna(histogram.iloc[-1])