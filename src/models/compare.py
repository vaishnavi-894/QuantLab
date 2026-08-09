"""
Model Comparison

Purpose - Compare multiple machine learning models.

Responsibilities :
- Train different models
- Evaluate each model
- Return comparison metrics
"""

import pandas as pd

from sklearn.ensemble import (
    RandomForestClassifier,
    GradientBoostingClassifier,
)

from sklearn.linear_model import (
    LogisticRegression,
)

from src.models.train import train_model
from src.models.evaluate import evaluate_model

def compare_models(
    X_train: pd.DataFrame,
    X_test: pd.DataFrame,
    y_train: pd.Series,
    y_test: pd.Series,
):
    models = {
    "Random Forest": RandomForestClassifier(
        random_state=42
    ),

    "Logistic Regression": LogisticRegression(
        random_state=42,
        max_iter=1000,
    ),

    "Gradient Boosting": GradientBoostingClassifier(
        random_state=42,
    ),
    }

    results = {}

    for name, model in models.items():

        trained_model = train_model(
        model,
        X_train,
        y_train,
    )

        metrics = evaluate_model(
        trained_model,
        X_test,
        y_test,
    )

        results[name] = metrics

    return results