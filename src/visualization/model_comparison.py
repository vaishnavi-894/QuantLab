"""
Model Comparison Visualization

Purpose
Visualize model comparison metrics.
"""

import matplotlib.pyplot as plt


def plot_model_accuracy(
    results: dict,
):
    """
    Plot model accuracies.

    Parameters
    ----------
    results : dict
        Output from compare_models().

    Returns
    -------
    matplotlib.figure.Figure
        Accuracy comparison plot.
    """

    names = list(results.keys())

    accuracies = [
        results[name]["accuracy"]
        for name in names
    ]

    fig, ax = plt.subplots(
        figsize=(7, 5),
    )

    ax.bar(
        names,
        accuracies,
    )

    ax.set_title(
        "Model Accuracy Comparison",
    )

    ax.set_ylabel(
        "Accuracy",
    )

    ax.set_ylim(
        0,
        1,
    )

    plt.xticks(rotation=15)

    plt.tight_layout()

    return fig