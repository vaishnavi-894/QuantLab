import pandas as pd
import numpy as np
from src.analysis.returns import calculate_daily_returns
from src.analysis.returns import calculate_log_returns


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

def test_calculate_log_returns():
    """
    Test logarithmic return calculation.
    """
    data = pd.DataFrame(
        {
            "Close": [100, 105, 110]
        }
    )

    log_returns = calculate_log_returns(data)

    # -------------------------------
    # Assert
    # -------------------------------

    assert isinstance(log_returns, pd.Series)

    expected = np.log(105 / 100)

    assert round(log_returns.iloc[0], 6) == round(expected, 6)

    assert len(log_returns) == 2