"""""
Purpose - Generate a complete feature matrix for machine learning.
Responsibilities:
- Call all feature engineering modules
- Combine generated features
- Return a single DataFrame
"""
import pandas as pd

from src.features.trend import (
    calculate_sma,
    calculate_ema,
)

from src.features.momentum import (
    calculate_rsi,
    calculate_macd,
    calculate_signal_line,
    calculate_macd_histogram,
)

from src.features.volatility import (
    calculate_bollinger_middle_band,
    calculate_bollinger_upper_band,
    calculate_bollinger_lower_band,
)

from src.features.volume import (
    calculate_obv,
    calculate_vwap,
)
def generate_feature_matrix(
    data: pd.DataFrame,
) -> pd.DataFrame:
    # Step 1 - Copy input dataframe.
    # 2 - Generate trend features.
    # 3 - Generate momentum features.
    # 4 - Generate volatility features.
    # 5 - Generate volume features.
    # 6 - Return feature dataframe.
    features = data.copy()
    features["SMA20"] = calculate_sma(data)

    features["EMA20"] = calculate_ema(data)
    features["RSI14"] = calculate_rsi(data)

    features["MACD"] = calculate_macd(data)

    features["MACD_SIGNAL"] = calculate_signal_line(data)

    features["MACD_HIST"] = calculate_macd_histogram(data)
    features["BB_MIDDLE"] = (
    calculate_bollinger_middle_band(data)
    )

    features["BB_UPPER"] = (
        calculate_bollinger_upper_band(data)
    )

    features["BB_LOWER"] = (
        calculate_bollinger_lower_band(data)
    )
    features["OBV"] = calculate_obv(data)

    features["VWAP"] = calculate_vwap(data)
    return features