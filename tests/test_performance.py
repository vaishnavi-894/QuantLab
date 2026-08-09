import matplotlib.figure
import pandas as pd

from src.visualization.performance import (
    plot_portfolio_value,
)


def test_plot_portfolio_value():

    portfolio = pd.DataFrame(
        {
            "Portfolio Value": [
                10000,
                10100,
                10050,
                10300,
                10400,
            ]
        }
    )

    figure = plot_portfolio_value(
        portfolio
    )

    assert isinstance(
        figure,
        matplotlib.figure.Figure,
    )