import matplotlib.figure
import pandas as pd

from src.visualization.price_chart import (
    plot_price_chart,
)


def test_plot_price_chart():

    data = pd.DataFrame(
        {
            "Close": [
                100,
                102,
                101,
                105,
                107,
            ]
        }
    )

    figure = plot_price_chart(
        data,
    )

    assert isinstance(
        figure,
        matplotlib.figure.Figure,
    )