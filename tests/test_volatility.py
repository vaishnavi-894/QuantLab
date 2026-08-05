import pandas as pd

from src.analysis.volatility import (
    calculate_rolling_volatility,
)
from src.analysis.volatility import (
    calculate_annualized_volatility,
)


def test_calculate_rolling_volatility():
    """
    Test rolling volatility calculation.
    """

    returns = pd.Series(
        [0.01, 0.02, -0.01, 0.03, -0.02]
    )

    rolling = calculate_rolling_volatility(
        returns,
        window=3,
    )

    # Function should return a pandas Series
    assert isinstance(rolling, pd.Series)

    # Output length should match input length
    assert len(rolling) == len(returns)

    # First (window - 1) values should be NaN
    assert rolling.iloc[0] != rolling.iloc[0]
    assert rolling.iloc[1] != rolling.iloc[1]

    # Third value should be computed
    assert pd.notna(rolling.iloc[2])

def test_calculate_annualized_volatility():
    """
    Test annualized volatility calculation.
    """

    returns = pd.Series(
        [0.01, 0.02, -0.01, 0.03, -0.02]
    )

    annualized = calculate_annualized_volatility(
        returns
    )

    assert isinstance(
        annualized,
        float,
    )

    assert annualized > 0