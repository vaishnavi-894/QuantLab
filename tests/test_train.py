import pandas as pd
import tempfile
import os

from src.models.train import split_dataset
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression


from src.models.train import (
    split_dataset,
    train_random_forest,
    save_model,
    load_model,
    train_model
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

def test_save_and_load_model():
    """
    Test saving and loading a trained model.
    """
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

    with tempfile.TemporaryDirectory() as temp_dir:

        filepath = os.path.join(
            temp_dir,
            "random_forest.pkl",
        )

        # Save model

        save_model(
            model,
            filepath,
        )

        assert os.path.exists(filepath)

        # Load model

        loaded_model = load_model(
            filepath,
        )

        assert isinstance(
            loaded_model,
            RandomForestClassifier,
        )

def test_train_model():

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

    model = LogisticRegression()

    trained_model = train_model(
        model,
        X_train,
        y_train,
    )

    assert isinstance(
        trained_model,
        LogisticRegression,
    )