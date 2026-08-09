import matplotlib.figure

from src.visualization.model_comparison import (
    plot_model_accuracy,
)


def test_plot_model_accuracy():

    results = {
        "Random Forest": {
            "accuracy": 0.82,
        },
        "Logistic Regression": {
            "accuracy": 0.76,
        },
        "Gradient Boosting": {
            "accuracy": 0.84,
        },
    }

    figure = plot_model_accuracy(
        results,
    )

    assert isinstance(
        figure,
        matplotlib.figure.Figure,
    )