"""
Pipeline

Purpose
Execute the complete QuantLab workflow.

Responsibilities :
- Data ingestion
- Data cleaning
- Feature engineering
- Model training
- Model evaluation
- Prediction
- Backtesting
"""

import pandas as pd

from src.data.download import download_stock_data
from src.data.clean import clean_market_data

from src.models.dataset import prepare_dataset
from src.models.train import (
    split_dataset,
    train_random_forest,
)

from src.models.evaluate import evaluate_model
from src.models.predict import predict

from src.backtesting.strategy import generate_signals
from src.backtesting.portfolio import track_portfolio
from src.backtesting.metrics import evaluate_backtest

def run_pipeline(
    ticker: str,
    start_date: str,
    end_date: str,
):
    """
    Execute complete QuantLab pipeline.
    """
    # Download

    data = download_stock_data(
        ticker,
        start_date,
        end_date,
    )

    # Clean

    data = clean_market_data(data)

    # Dataset

    X, y = prepare_dataset(data)

    # Split

    X_train, X_test, y_train, y_test = split_dataset(
        X,
        y,
    )

    # Train

    model = train_random_forest(
        X_train,
        y_train,
    )

    # Evaluate ML

    evaluation = evaluate_model(
        model,
        X_test,
        y_test,
    )

    # Predict

    predictions = predict(
        model,
        X_test,
    )

    # Trading Signals

    signals = generate_signals(
        predictions,
    )

    # Portfolio

    portfolio = track_portfolio(
        prices=data.loc[X_test.index, "Close"],
        signals=signals,
    )

    # Backtest Metrics

    backtest_metrics = evaluate_backtest(
        portfolio,
    )

    return {
        "model": model,
        "evaluation": evaluation,
        "portfolio": portfolio,
        "backtest": backtest_metrics,
    }