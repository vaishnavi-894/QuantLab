import pandas as pd

from src.data.validate import validate_market_data


def test_empty_dataframe():

    empty_df = pd.DataFrame()

    assert validate_market_data(empty_df) is False