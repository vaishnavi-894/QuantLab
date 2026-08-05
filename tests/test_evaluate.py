import numpy as np
import pandas as pd

from src.models.train import (
    split_dataset,
    train_random_forest,
)

from src.models.evaluate import (
    evaluate_accuracy,
    evaluate_precision,
    evaluate_recall,
    evaluate_f1,
    evaluate_roc_auc,
    evaluate_confusion_matrix,
    evaluate_model
)


def create_sample_model():
    """
    Create a sample trained model for testing.
    """

    X = pd.DataFrame(
        {
            "feature1": range(100),
            "feature2": range(100, 200),
        }
    )

    # Alternate classes so train and test both contain 0s and 1s
    y = pd.Series([0, 1] * 50)

    X_train, X_test, y_train, y_test = split_dataset(
        X,
        y,
    )

    model = train_random_forest(
        X_train,
        y_train,
    )

    return model, X_test, y_test


def test_evaluate_accuracy():
    """
    Test model accuracy evaluation.
    """

    model, X_test, y_test = create_sample_model()

    accuracy = evaluate_accuracy(
        model,
        X_test,
        y_test,
    )

    assert isinstance(accuracy, float)
    assert 0.0 <= accuracy <= 1.0


def test_evaluate_precision():
    """
    Test model precision evaluation.
    """

    model, X_test, y_test = create_sample_model()

    precision = evaluate_precision(
        model,
        X_test,
        y_test,
    )

    assert isinstance(precision, float)
    assert 0.0 <= precision <= 1.0


def test_evaluate_recall():
    """
    Test model recall evaluation.
    """

    model, X_test, y_test = create_sample_model()

    recall = evaluate_recall(
        model,
        X_test,
        y_test,
    )

    assert isinstance(recall, float)
    assert 0.0 <= recall <= 1.0


def test_evaluate_f1():
    """
    Test model F1 evaluation.
    """

    model, X_test, y_test = create_sample_model()

    f1 = evaluate_f1(
        model,
        X_test,
        y_test,
    )

    assert isinstance(f1, float)
    assert 0.0 <= f1 <= 1.0


def test_evaluate_roc_auc():
    """
    Test ROC-AUC evaluation.
    """

    model, X_test, y_test = create_sample_model()

    roc_auc = evaluate_roc_auc(
        model,
        X_test,
        y_test,
    )

    assert isinstance(roc_auc, float)
    assert 0.0 <= roc_auc <= 1.0


def test_evaluate_confusion_matrix():
    """
    Test confusion matrix evaluation.
    """

    model, X_test, y_test = create_sample_model()

    matrix = evaluate_confusion_matrix(
        model,
        X_test,
        y_test,
    )

    assert isinstance(matrix, np.ndarray)

    assert matrix.shape == (2, 2)

def test_evaluate_model():
    """
    Test complete model evaluation.
    """

    model, X_test, y_test = create_sample_model()

    metrics = evaluate_model(
        model,
        X_test,
        y_test,
    )

    assert isinstance(metrics, dict)

    assert "accuracy" in metrics
    assert "precision" in metrics
    assert "recall" in metrics
    assert "f1_score" in metrics
    assert "roc_auc" in metrics
    assert "confusion_matrix" in metrics

    assert isinstance(metrics["confusion_matrix"], np.ndarray)