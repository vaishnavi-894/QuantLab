from src.analysis.summary import generate_summary

from src.analysis.price import generate_price_statistics

from src.analysis.returns import (
    calculate_daily_returns,
    calculate_log_returns,
    calculate_cumulative_returns,
    generate_return_statistics,
)

from src.analysis.volatility import (
    calculate_rolling_volatility,
    calculate_annualized_volatility,
)
def run_eda(data):
    # Step 1 - Generate dataset summary.
    # 2 - Generate price statistics.
    # 3 - Calculate daily returns.
    # 4 - Calculate log returns.
    # 5 - Calculate cumulative returns.
    # 6 - Generate return statistics.
    # 7 - Calculate rolling volatility.
    # 8 - Calculate annualized volatility.
    # 9 - Return complete analysis report.

    summary = generate_summary(data)

    price = generate_price_statistics(data)

    daily_returns = calculate_daily_returns(data)

    log_returns = calculate_log_returns(data)

    cumulative_returns = calculate_cumulative_returns(
        daily_returns
    )

    return_stats = generate_return_statistics(
        daily_returns
    )

    rolling_volatility = calculate_rolling_volatility(
        daily_returns
    )

    annualized_volatility = calculate_annualized_volatility(
        daily_returns
    )
    return {
        "summary": summary,
        "price_statistics": price,
        "daily_returns": daily_returns,
        "log_returns": log_returns,
        "cumulative_returns": cumulative_returns,
        "return_statistics": return_stats,
        "rolling_volatility": rolling_volatility,
        "annualized_volatility": annualized_volatility,
    }