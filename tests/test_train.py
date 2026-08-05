import pandas as pd

from src.models.train import split_dataset
from sklearn.ensemble import RandomForestClassifier

from src.models.train import (
    split_dataset,
    train_random_forest,
)

def test_split_dataset():
    """
    Test train-test split.
    """
    X = pd.DataFrame(
        {
            "A": range(100)
        }
    )

    y = pd.Series(range(100))
    X_train, X_test, y_train, y_test = split_dataset(
        X,
        y,
    )

    assert len(X_train) == 80
    assert len(X_test) == 20

    assert len(y_train) == 80
    assert len(y_test) == 20

    # Check chronological split
    assert X_train.iloc[-1]["A"] == 79
    assert X_test.iloc[0]["A"] == 80

def test_train_random_forest():
    """
    Test Random Forest training.
    """
    X = pd.DataFrame(
        {
            "feature1": range(100),
            "feature2": range(100, 200),
        }
    )

    y = pd.Series(
        [0] * 50 + [1] * 50
    )

    X_train, X_test, y_train, y_test = split_dataset(
        X,
        y,
    )
    model = train_random_forest(
        X_train,
        y_train,
    )

    assert isinstance(
        model,
        RandomForestClassifier,
    )

    assert hasattr(
        model,
        "feature_importances_",
    )