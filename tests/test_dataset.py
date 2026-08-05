import pandas as pd

from src.models.dataset import (
    create_target,
    prepare_dataset,
)


def test_create_target():
    """
    Test binary target creation.
    """
    data = pd.DataFrame(
        {
            "Close": [100, 102, 101, 105]
        }
    )

    target = create_target(data)

    assert isinstance(target, pd.Series)

    assert len(target) == len(data)

    assert target.iloc[0] == 1
    assert target.iloc[1] == 0
    assert target.iloc[2] == 1
    assert target.iloc[3] == 0

def test_prepare_dataset():
    """
    Test dataset preparation.
    """
    data = pd.DataFrame(
        {
            "Open": range(100, 140),
            "High": range(101, 141),
            "Low": range(99, 139),
            "Close": range(100, 140),
            "Volume": range(1000, 1040),
        }
    )
    X, y = prepare_dataset(data)

    assert isinstance(X, pd.DataFrame)
    assert isinstance(y, pd.Series)

    assert len(X) == len(y)

    assert "Target" not in X.columns

    assert len(X) > 0