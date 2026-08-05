import pandas as pd
import numpy as np
from src.analysis.returns import calculate_daily_returns
from src.analysis.returns import calculate_log_returns
from src.analysis.returns import calculate_cumulative_returns
from src.analysis.returns import generate_return_statistics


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

def test_calculate_cumulative_returns():
    """
    Test cumulative compounded returns.
    """
    data = pd.DataFrame(
        {
            "Close": [100, 105, 110]
        }
    )

    daily_returns = calculate_daily_returns(data)

    cumulative_returns = calculate_cumulative_returns(
        daily_returns
    )

    expected = (1 + daily_returns).cumprod() - 1

    assert isinstance(cumulative_returns, pd.Series)

    assert np.allclose(
        cumulative_returns.values,
        expected.values
    )

def test_generate_return_statistics():
    data = pd.DataFrame(
    {
        "Close": [100, 105, 110]
    }
)
    daily_returns = calculate_daily_returns(data)

    stats = generate_return_statistics(daily_returns)
    assert isinstance(stats, dict)

    assert "mean_return" in stats

    assert "median_return" in stats

    assert "std_return" in stats

    assert "best_day" in stats

    assert "worst_day" in stats

    assert "positive_days" in stats

    assert "negative_days" in stats