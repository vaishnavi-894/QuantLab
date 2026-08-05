"""
Trading Strategy
Purpose-Convert machine learning predictions into trading signals.
Responsibilities
- BUY
- SELL
- HOLD

This module should never
- train models
- execute trades
- calculate profits
"""

import pandas as pd

def generate_signals(
    predictions,
) -> pd.Series:
    """
    Convert predictions into
    trading signals.

    Parameters
    predictions
        Model predictions.

    Returns
    pd.Series
        Trading signals.
    """
    # Step 1 - Create empty list.
    # Step 2 - Loop through predictions.
    # Step 3 - Convert

    #1 → BUY

    #0 → SELL

    # Step 4
    # Return signals.
    signals = []

    for prediction in predictions:

        if prediction == 1:
            signals.append("BUY")

        else:
            signals.append("SELL")

    return pd.Series(signals)
