import pandas as pd

from src.analysis.eda import run_eda


def test_run_eda_returns_dictionary():
    """
    Test complete EDA pipeline.
    """

    data = pd.DataFrame(
        {
            "Open": [100, 101, 102],
            "High": [101, 102, 103],
            "Low": [99, 100, 101],
            "Close": [100, 101, 102],
            "Volume": [1000, 1200, 1100],
        }
    )

    data.index = pd.date_range(
        start="2025-01-01",
        periods=3,
        freq="D",
    )

    report = run_eda(data)

    assert isinstance(report, dict)

    assert "summary" in report
    assert "price_statistics" in report
    assert "daily_returns" in report
    assert "log_returns" in report
    assert "cumulative_returns" in report
    assert "return_statistics" in report
    assert "rolling_volatility" in report
    assert "annualized_volatility" in report