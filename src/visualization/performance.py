"""
Portfolio Performance Visualization

Purpose
Visualize portfolio value over time.
"""

import matplotlib.pyplot as plt
import pandas as pd


def plot_portfolio_value(
    portfolio: pd.DataFrame,
):
    """
    Plot portfolio value over time.

    Parameters
    ----------
    portfolio : pd.DataFrame
        Portfolio history.

    Returns
    -------
    matplotlib.figure.Figure
        Portfolio value plot.
    """

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.plot(
        portfolio["Portfolio Value"]
    )

    ax.set_title("Portfolio Value")

    ax.set_xlabel("Time")

    ax.set_ylabel("Portfolio Value")

    ax.grid(True)

    plt.tight_layout()

    return fig