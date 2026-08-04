import pandas as pd

from src.analysis.price import generate_price_statistics


def test_returns_dictionary():
    """
    Test that generate_price_statistics()
    returns a dictionary.
    """

    data = pd.DataFrame(
        {
            "Open": [100, 200, 300],
            "High": [110, 210, 310],
            "Low": [90, 190, 290],
            "Close": [100, 200, 300],
            "Volume": [1000, 2000, 3000],
        }
    )

    stats = generate_price_statistics(data)

    assert isinstance(stats, dict)


def test_mean_close_price():
    """
    Test mean closing price.
    """

    data = pd.DataFrame(
        {
            "Open": [100, 200, 300],
            "High": [110, 210, 310],
            "Low": [90, 190, 290],
            "Close": [100, 200, 300],
            "Volume": [1000, 2000, 3000],
        }
    )

    stats = generate_price_statistics(data)

    assert stats["mean_close"] == 200


def test_min_and_max_close_price():
    """
    Test minimum and maximum closing prices.
    """

    data = pd.DataFrame(
        {
            "Open": [100, 200, 300],
            "High": [110, 210, 310],
            "Low": [90, 190, 290],
            "Close": [100, 200, 300],
            "Volume": [1000, 2000, 3000],
        }
    )

    stats = generate_price_statistics(data)

    assert stats["min_close"] == 100
    assert stats["max_close"] == 300