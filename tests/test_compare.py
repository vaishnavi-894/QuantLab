import pandas as pd

from src.models.train import split_dataset
from src.models.compare import compare_models

def test_compare_models():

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

    results = compare_models(
        X_train,
        X_test,
        y_train,
        y_test,
    )

    assert isinstance(
        results,
        dict,
    )

    assert "Random Forest" in results

    assert "Logistic Regression" in results

    assert "Gradient Boosting" in results

    assert "accuracy" in results["Random Forest"]

    assert "f1_score" in results["Random Forest"]