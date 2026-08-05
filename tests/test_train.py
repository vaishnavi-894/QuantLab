import pandas as pd

from src.models.train import split_dataset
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