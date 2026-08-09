import pandas as pd
import matplotlib.figure

from src.models.train import (
    split_dataset,
    train_random_forest,
)

from src.visualization.feature_importance import (
    plot_feature_importance,
)


def test_plot_feature_importance():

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

    figure = plot_feature_importance(
        model,
        X.columns,
    )

    assert isinstance(
        figure,
        matplotlib.figure.Figure,
    )