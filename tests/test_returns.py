import pandas as pd

from src.analysis.returns import calculate_daily_returns


def test_calculate_daily_returns():
    """
    Test daily percentage return calculation.
    """

    # -------------------------------
    # Arrange
    # -------------------------------
    data = pd.DataFrame(
        {
            "Close": [100, 105, 110]
        }
    )

    # -------------------------------
    # Act
    # -------------------------------
    daily_returns = calculate_daily_returns(data)

    # -------------------------------
    # Assert
    # -------------------------------

    # Should return a pandas Series
    assert isinstance(daily_returns, pd.Series)

    # First return: (105 - 100) / 100 = 0.05
    assert round(daily_returns.iloc[0], 2) == 0.05

    # Second return: (110 - 105) / 105 = 0.047619...
    assert round(daily_returns.iloc[1], 4) == 0.0476

    # First NaN from pct_change() should be removed
    assert len(daily_returns) == 2