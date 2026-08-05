"""
Model Prediction

Purpose - Generate predictions using a trained model.

Responsibilities :
- Predict class labels
- Predict class probabilities

This module should never
- train models
- evaluate models
- engineer features
"""
import pandas as pd

def predict(
    model,
    X: pd.DataFrame,
):
    """
    Predict class labels.

    Parameters
    model
        Trained classifier.

    X : pd.DataFrame
        Feature matrix.

    Returns
    pd.Series
        Predicted labels.
    """
    # Step 1 - Generate predictions.
    # Step 2 - Return predictions.

    predictions = model.predict(X)

    return predictions

def predict_probability(
    model,
    X: pd.DataFrame,
):
    """
    Predict class probabilities.

    Parameters
    ----------
    model
        Trained classifier.

    X : pd.DataFrame
        Feature matrix.

    Returns
    -------
    numpy.ndarray
        Prediction probabilities.
    """
    # Step 1 - Generate prediction probabilities.
    # Step 2 - Return probabilities.

    probabilities = model.predict_proba(X)

    return probabilities