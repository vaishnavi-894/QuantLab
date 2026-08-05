"""
Model Evaluation
Purpose :
Evaluate trained machine learning models.
Responsibilities :
- Generate predictions
- Compute evaluation metrics

This module should never
- train models
- download data
- engineer features
"""
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix
)

def evaluate_accuracy(
    model,
    X_test: pd.DataFrame,
    y_test: pd.Series,
) -> float:
    """
    Evaluate model accuracy.
    Parameters 
    model
        Trained classifier.

    X_test : pd.DataFrame
        Testing features.

    y_test : pd.Series
        Testing target.

    Returns : float
        Accuracy score.
    """
    predictions = model.predict(
    X_test
)

    accuracy = accuracy_score(
        y_test,
        predictions,
    )

    return accuracy

def evaluate_precision(
    model,
    X_test: pd.DataFrame,
    y_test: pd.Series,
) -> float:
    
    predictions = model.predict(X_test)

    precision = precision_score(
        y_test,
        predictions,
        zero_division=0,
    )

    return precision

def evaluate_recall(
    model,
    X_test: pd.DataFrame,
    y_test: pd.Series,
) -> float:

    predictions = model.predict(
        X_test
    )

    recall = recall_score(
        y_test,
        predictions,
        zero_division=0,
    )

    return recall

def evaluate_f1(
    model,
    X_test: pd.DataFrame,
    y_test: pd.Series,
) -> float:
    """
    Evaluate model F1 score.
    """

    predictions = model.predict(X_test)

    f1 = f1_score(
        y_test,
        predictions,
        zero_division=0,
    )

    return f1


def evaluate_roc_auc(
    model,
    X_test: pd.DataFrame,
    y_test: pd.Series,
) -> float:
    """
    Evaluate ROC-AUC score.
    """

    probabilities = model.predict_proba(X_test)[:, 1]

    roc_auc = roc_auc_score(
        y_test,
        probabilities,
    )

    return roc_auc


def evaluate_confusion_matrix(
    model,
    X_test: pd.DataFrame,
    y_test: pd.Series,
):
    """
    Compute confusion matrix.
    """

    predictions = model.predict(X_test)

    matrix = confusion_matrix(
        y_test,
        predictions,
    )

    return matrix

def evaluate_model(
    model,
    X_test: pd.DataFrame,
    y_test: pd.Series,
) -> dict:
    """
    Evaluate a trained model using all metrics.

    Parameters
    model
        Trained classifier.

    X_test : pd.DataFrame
        Testing features.

    y_test : pd.Series
        Testing target.

    Returns
    dict
        Dictionary containing evaluation metrics.
    """
    # Step 2
    # Store metrics in dictionary.
    #
    # Step 3
    # Return dictionary.

    metrics = {
        "accuracy": evaluate_accuracy(
            model,
            X_test,
            y_test,
        ),
        "precision": evaluate_precision(
            model,
            X_test,
            y_test,
        ),
        "recall": evaluate_recall(
            model,
            X_test,
            y_test,
        ),
        "f1_score": evaluate_f1(
            model,
            X_test,
            y_test,
        ),
        "roc_auc": evaluate_roc_auc(
            model,
            X_test,
            y_test,
        ),
        "confusion_matrix": evaluate_confusion_matrix(
            model,
            X_test,
            y_test,
        ),
    }

    return metrics