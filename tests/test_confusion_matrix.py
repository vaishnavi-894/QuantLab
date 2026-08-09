import matplotlib.figure
import numpy as np

from src.visualization.confusion_matrix import (
    plot_confusion_matrix,
)


def test_plot_confusion_matrix():

    matrix = np.array(
        [
            [15, 2],
            [3, 20],
        ]
    )

    figure = plot_confusion_matrix(
        matrix,
    )

    assert isinstance(
        figure,
        matplotlib.figure.Figure,
    )