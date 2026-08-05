import numpy as np
import pandas as pd

from src.models.train import (
    split_dataset,
    train_random_forest,
)

from src.models.predict import (
    predict,
    predict_probability,
)

def create_sample_model():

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

    return model, X_test

def test_predict():

    model, X_test = create_sample_model()

    predictions = predict(
        model,
        X_test,
    )

    assert isinstance(
        predictions,
        np.ndarray,
    )

    assert len(predictions) == len(X_test)

def test_predict_probability():

    model, X_test = create_sample_model()

    probabilities = predict_probability(
        model,
        X_test,
    )

    assert isinstance(
        probabilities,
        np.ndarray,
    )

    assert probabilities.shape[0] == len(X_test)

    assert probabilities.shape[1] == 2