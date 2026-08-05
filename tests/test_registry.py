import pandas as pd

from src.features.registry import (
    generate_feature_matrix,
)
def test_generate_feature_matrix():
    """
    Test complete feature generation.
    """
    data = pd.DataFrame(
        {
            "Open": range(100, 130),
            "High": range(101, 131),
            "Low": range(99, 129),
            "Close": range(100, 130),
            "Volume": range(1000, 1030),
        }
    )
    features = generate_feature_matrix(data)
    assert isinstance(features, pd.DataFrame)

    assert "SMA20" in features.columns
    assert "EMA20" in features.columns
    assert "RSI14" in features.columns
    assert "MACD" in features.columns
    assert "MACD_SIGNAL" in features.columns
    assert "MACD_HIST" in features.columns
    assert "BB_MIDDLE" in features.columns
    assert "BB_UPPER" in features.columns
    assert "BB_LOWER" in features.columns
    assert "OBV" in features.columns
    assert "VWAP" in features.columns