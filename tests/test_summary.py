import pandas as pd

from src.analysis.summary import generate_summary


def test_generate_summary_returns_dictionary():

    # -------------------------------
    # Arrange
    # -------------------------------
    data = pd.DataFrame(
        {
            "Open": [100, 101, 102, 103, 104],
            "High": [101, 102, 103, 104, 105],
            "Low": [99, 100, 101, 102, 103],
            "Close": [100, 101, 102, 103, 104],
            "Volume": [1000, 1001, 1002, 1003, 1004],
        }
    )

    # Since generate_summary uses the index as dates,
    # create a date index.
    data.index = pd.date_range(
        start="2025-01-01",
        periods=5,
        freq="D"
    )

    # -------------------------------
    # Act
    # -------------------------------
    summary = generate_summary(data)

    # -------------------------------
    # Assert
    # -------------------------------
    assert isinstance(summary, dict)
    assert summary["rows"] == 5
    assert summary["columns"] == 5