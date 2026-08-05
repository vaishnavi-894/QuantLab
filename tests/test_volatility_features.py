import pandas as pd

from src.features.volatility import (
    calculate_bollinger_middle_band,
    calculate_bollinger_upper_band, 
    calculate_bollinger_lower_band

)
def test_calculate_bollinger_middle_band():
    """
    Test Bollinger Middle Band calculation.
    """

    data = pd.DataFrame(
        {
            "Close": [10, 20, 30, 40, 50]
        }
    )

    middle = calculate_bollinger_middle_band(
        data,
        window=3,
    )

    assert isinstance(
        middle,
        pd.Series,
    )

    assert pd.isna(middle.iloc[0])
    assert pd.isna(middle.iloc[1])

    assert middle.iloc[2] == 20
    assert middle.iloc[3] == 30
    assert middle.iloc[4] == 40

def test_calculate_bollinger_upper_band():
    """
    Test Bollinger Upper Band calculation.
    """
    data = pd.DataFrame(
        {
            "Close": [10, 20, 30, 40, 50]
        }
    )

    upper_band = calculate_bollinger_upper_band(
        data,
        window=3,
    )

    assert isinstance(
        upper_band,
        pd.Series,
    )

    assert pd.isna(upper_band.iloc[0])
    assert pd.isna(upper_band.iloc[1])

    assert pd.notna(upper_band.iloc[2])
    assert pd.notna(upper_band.iloc[3])
    assert pd.notna(upper_band.iloc[4])

def test_calculate_bollinger_lower_band():
    """
    Test Bollinger Lower Band calculation.
    """
    data = pd.DataFrame(
        {
            "Close": [10, 20, 30, 40, 50]
        }
    )


    lower_band = calculate_bollinger_lower_band(
        data,
        window=3,
    )

    assert isinstance(
        lower_band,
        pd.Series,
    )

    assert pd.isna(lower_band.iloc[0])
    assert pd.isna(lower_band.iloc[1])

    assert pd.notna(lower_band.iloc[2])
    assert pd.notna(lower_band.iloc[3])
    assert pd.notna(lower_band.iloc[4])