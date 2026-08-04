"""
Purpose - Compute descriptive statistics for stock prices.
Responsibilities:
- Mean closing price
- Median closing price
- Minimum closing price
- Maximum closing price
- Standard deviation
"""
import pandas as pd
def generate_price_statistics(data: pd.DataFrame) -> dict:
    # Step 1 : Extract Close prices.
    #2 : Calculate mean.
    #3 : Calculate median.
    #4 : Calculate minimum.
    #5 : Calculate maximum.
    #6 : Calculate standard deviation.
    #7 : Return dictionary.

    close = data["Close"]
    mean_price = close.mean()

    median_price = close.median()

    minimum_price = close.min()

    maximum_price = close.max()

    std_price = close.std()

    return {
    "mean_close": mean_price,
    "median_close": median_price,
    "min_close": minimum_price,
    "max_close": maximum_price,
    "std_close": std_price,
}