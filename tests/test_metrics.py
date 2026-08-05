import pandas as pd

from src.backtesting.metrics import (
    calculate_total_return,
)
def test_calculate_total_return():

    portfolio = pd.DataFrame(
        {
            "Portfolio Value": [
                10000,
                10100,
                10300,
                10500,
            ]
        }
    )

    total_return = calculate_total_return(
        portfolio
    )

    assert isinstance(
        total_return,
        float,
    )

    assert total_return == 0.05