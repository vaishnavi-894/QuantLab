import matplotlib.figure
import pandas as pd

from src.models.train import (
    split_dataset,
    train_random_forest,
)

from src.visualization.roc_curve import (
    plot_roc_curve,
)


def test_plot_roc_curve():

    X = pd.DataFrame(
        {
            "feature1": range(100),
            "feature2": range(100, 200),
        }
    )

    y = pd.Series(
        [0, 1] * 50
    )

    X_train, X_test, y_train, y_test = split_dataset(
        X,
        y,
    )

    model = train_random_forest(
        X_train,
        y_train,
    )

    figure = plot_roc_curve(
        model,
        X_test,
        y_test,
    )

    assert isinstance(
        figure,
        matplotlib.figure.Figure,
    )