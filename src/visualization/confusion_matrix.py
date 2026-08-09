
"""
Confusion Matrix Visualization

Purpose
Visualize confusion matrix.
"""

import matplotlib.pyplot as plt
import numpy as np


def plot_confusion_matrix(
    matrix: np.ndarray,
):
    """
    Plot confusion matrix.

    Parameters
    ----------
    matrix : np.ndarray
        Confusion matrix.

    Returns
    -------
    matplotlib.figure.Figure
        Confusion matrix figure.
    """

    fig, ax = plt.subplots(
        figsize=(5, 5),
    )

    image = ax.imshow(
        matrix,
    )

    ax.set_title(
        "Confusion Matrix",
    )

    ax.set_xlabel(
        "Predicted",
    )

    ax.set_ylabel(
        "Actual",
    )

    ax.set_xticks([0, 1])
    ax.set_yticks([0, 1])

    ax.set_xticklabels(
        ["Sell", "Buy"],
    )

    ax.set_yticklabels(
        ["Sell", "Buy"],
    )

    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            ax.text(
                j,
                i,
                matrix[i, j],
                ha="center",
                va="center",
            )

    fig.colorbar(
        image,
        ax=ax,
    )

    plt.tight_layout()

    return fig