import pandas as pd

from src.backtesting.metrics import (
    calculate_total_return,
    calculate_daily_returns,
    calculate_cumulative_returns,
    calculate_max_drawdown,
    calculate_sharpe_ratio,
    calculate_win_rate,
    evaluate_backtest,
)


def create_sample_portfolio():

    return pd.DataFrame(
        {
            "Portfolio Value": [
                10000,
                10100,
                10050,
                10300,
                10400,
            ]
        }
    )


def test_calculate_total_return():

    portfolio = create_sample_portfolio()

    total_return = calculate_total_return(
        portfolio
    )

    assert isinstance(
        total_return,
        float,
    )

    assert round(total_return, 2) == 0.04


def test_calculate_daily_returns():

    portfolio = create_sample_portfolio()

    daily_returns = calculate_daily_returns(
        portfolio
    )

    assert isinstance(
        daily_returns,
        pd.Series,
    )

    assert len(daily_returns) == len(portfolio)

    assert daily_returns.iloc[0] == 0


def test_calculate_cumulative_returns():

    portfolio = create_sample_portfolio()

    cumulative_returns = calculate_cumulative_returns(
        portfolio
    )

    assert isinstance(
        cumulative_returns,
        pd.Series,
    )

    assert len(cumulative_returns) == len(portfolio)


def test_calculate_max_drawdown():

    portfolio = create_sample_portfolio()

    max_drawdown = calculate_max_drawdown(
        portfolio
    )

    assert isinstance(
        max_drawdown,
        float,
    )

    assert max_drawdown <= 0


def test_calculate_sharpe_ratio():

    portfolio = create_sample_portfolio()

    sharpe = calculate_sharpe_ratio(
        portfolio
    )

    assert isinstance(
        sharpe,
        float,
    )


def test_calculate_win_rate():

    portfolio = create_sample_portfolio()

    win_rate = calculate_win_rate(
        portfolio
    )

    assert isinstance(
        win_rate,
        float,
    )

    assert 0 <= win_rate <= 1


def test_evaluate_backtest():

    portfolio = create_sample_portfolio()

    metrics = evaluate_backtest(
        portfolio
    )

    assert isinstance(
        metrics,
        dict,
    )

    assert "total_return" in metrics
    assert "max_drawdown" in metrics
    assert "sharpe_ratio" in metrics
    assert "win_rate" in metrics