"""
Model Training

Purpose - Train machine learning models.
Responsibilities :
- Split dataset
- Train baseline model
- Save trained model

This module should never
- download data
- engineer features
- evaluate models
"""
import joblib
import pandas as pd
from pathlib import Path

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

def split_dataset(
    X: pd.DataFrame,
    y: pd.Series,
    test_size: float = 0.2,
    random_state: int = 42,
):
    """
    Split dataset into train and test sets.
    Parameters
    X : pd.DataFrame
        Feature matrix.

    y : pd.Series
        Target.

    test_size : float
        Fraction reserved for testing.

    random_state : int
        Random seed.

    Returns
    tuple
        X_train, X_test, y_train, y_test.
    """
    return train_test_split(
    X,
    y,
    test_size=test_size,
    random_state=random_state,
    shuffle=False,
)

def train_model(
    model,
    X_train: pd.DataFrame,
    y_train: pd.Series,
):
    """
    Train any scikit-learn model.

    Parameters
    model
        Any scikit-learn estimator.

    X_train : pd.DataFrame
        Training features.

    y_train : pd.Series
        Training target.

    Returns
    object
        Trained model.
    """

    model.fit(
        X_train,
        y_train,
    )

    return model

def train_random_forest(
    X_train: pd.DataFrame,
    y_train: pd.Series,
    n_estimators: int = 100,
    random_state: int = 42,
) -> RandomForestClassifier:
    """
    Train a Random Forest classifier.
    Parameters - X_train : pd.DataFrame
                Training features.

                y_train : pd.Series
                Training target.
    n_estimators : int
    Number of trees.

    random_state : int
        Random seed.

    Returns : RandomForestClassifier
            Trained model.
    """
    model = RandomForestClassifier(
    n_estimators=n_estimators,
    random_state=random_state,
)

    model.fit(
        X_train,
        y_train,
    )

    return train_model(
    model,
    X_train,
    y_train,
)

def save_model(
    model,
    filepath: str,
):
    """
    Save a trained model to disk.
    Parameters
    model
        Trained machine learning model.

    filepath : str
        Destination file path.
    """

    # Step 1
    # Create parent directory if needed.
    #
    # Step 2
    # Save model using joblib.

    path = Path(filepath)

    path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    joblib.dump(
        model,
        path,
    )

def load_model(
    filepath: str,
):
    """
    Load a trained model.

    Parameters
    filepath : str
        Saved model path.

    Returns
    object
        Loaded model.
    """

    return joblib.load(filepath)