import matplotlib.pyplot as plt
import pandas as pd

def plot_feature_importance(
    model,
    feature_names,
):
    """
    Plot Random Forest feature importance.

    Parameters
    model
        Trained Random Forest model.

    feature_names
        List of feature names.

    Returns
    matplotlib.figure.Figure
    Feature importance plot.
    """
    import matplotlib.pyplot as plt
import pandas as pd


def plot_feature_importance(
    model,
    feature_names,
):
    importance = pd.Series(
        model.feature_importances_,
        index=feature_names,
    ).sort_values(
        ascending=False
    )

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    importance.plot(
        kind="bar",
        ax=ax,
    )

    ax.set_title("Feature Importance")
    ax.set_ylabel("Importance")
    ax.set_xlabel("Features")

    plt.tight_layout()

    return fig