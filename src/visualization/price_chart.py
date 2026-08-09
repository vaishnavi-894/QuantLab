"""
Price Chart Visualization

Purpose
Visualize historical closing prices.
"""

import matplotlib.pyplot as plt
import pandas as pd


def plot_price_chart(
    data: pd.DataFrame,
):
    """
    Plot historical closing prices.

    Parameters
    ----------
    data : pd.DataFrame
        Market data.

    Returns
    -------
    matplotlib.figure.Figure
        Price chart.
    """

    fig, ax = plt.subplots(
        figsize=(10, 5),
    )

    ax.plot(
        data["Close"],
    )

    ax.set_title(
        "Closing Price",
    )

    ax.set_xlabel(
        "Time",
    )

    ax.set_ylabel(
        "Price",
    )

    ax.grid(True)

    plt.tight_layout()

    return fig