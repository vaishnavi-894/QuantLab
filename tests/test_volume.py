import pandas as pd

from src.features.volume import (
    calculate_obv,
    calculate_vwap,
)
def test_calculate_obv():
    """
    Test OBV calculation.
    """
    data = pd.DataFrame(
        {
            "Close": [100, 101, 102, 101, 103],
            "Volume": [1000, 1200, 1100, 1500, 1300],
        }
    )
    obv = calculate_obv(data)
    assert isinstance(obv, pd.Series)

    assert len(obv) == len(data)

    assert pd.notna(obv.iloc[-1])

def test_calculate_vwap():
    data = pd.DataFrame(
        {
            "High": [101, 102, 103, 104, 105],
            "Low": [99, 100, 101, 102, 103],
            "Close": [100, 101, 102, 103, 104],
            "Volume": [1000, 1200, 1100, 1500, 1300],
        }
    )

    vwap = calculate_vwap(
        data,
        window=3,
    )

    assert isinstance(vwap, pd.Series)

    assert len(vwap) == len(data)

    assert pd.notna(vwap.iloc[-1])