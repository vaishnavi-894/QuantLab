"""
ROC Curve Visualization

Purpose
Visualize the Receiver Operating Characteristic (ROC) Curve.
"""

import matplotlib.pyplot as plt
from sklearn.metrics import RocCurveDisplay


def plot_roc_curve(
    model,
    X_test,
    y_test,
):
    """
    Plot ROC Curve.

    Parameters
    ----------
    model
        Trained classifier.

    X_test
        Test feature matrix.

    y_test
        Test labels.

    Returns
    -------
    matplotlib.figure.Figure
        ROC curve figure.
    """

    fig, ax = plt.subplots(
        figsize=(6, 5),
    )

    RocCurveDisplay.from_estimator(
        model,
        X_test,
        y_test,
        ax=ax,
    )

    ax.set_title(
        "ROC Curve",
    )

    plt.tight_layout()

    return fig