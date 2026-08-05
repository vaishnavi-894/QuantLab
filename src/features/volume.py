"""
Volume Features
Purpose - Generate volume-based technical indicators.
Responsibilities :
- On Balance Volume (OBV)
- Volume Weighted Average Price (VWAP)

This module should never
- modify input data
- train models
- create plots
"""
import pandas as pd

from ta.volume import (
    OnBalanceVolumeIndicator,
    VolumeWeightedAveragePrice,
)
def calculate_obv(
    data: pd.DataFrame,
) -> pd.Series:
    """
    Calculate On Balance Volume.
    Parameters - data : pd.DataFrame
    Returns - pd.Series
    On Balance Volume.
    """
    # Step 1 - Extract Close prices.
    # 2 - Extract Volume.
    # 3 - Create OBV indicator.
    # 4 - Return OBV.
    close = data["Close"]

    volume = data["Volume"]

    obv_indicator = OnBalanceVolumeIndicator(
        close=close,
        volume=volume,
    )

    return obv_indicator.on_balance_volume()

def calculate_vwap(
    data: pd.DataFrame,
    window: int = 14,
) -> pd.Series:
    
    # Step 1 - Extract High, Low, Close and Volume.
    # Step 2 - Create VWAP indicator
    # Step 3 - Return VWAP.

    high = data["High"]
    low = data["Low"]
    close = data["Close"]
    volume = data["Volume"]

    vwap_indicator = VolumeWeightedAveragePrice(
        high=high,
        low=low,
        close=close,
        volume=volume,
        window=window,
    )

    return vwap_indicator.volume_weighted_average_price()