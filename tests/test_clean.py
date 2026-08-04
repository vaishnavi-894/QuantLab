import pandas as pd
import pytest

from src.data.clean import clean_market_data


def test_returns_dataframe():

    data = pd.DataFrame(
        {
            "Open":[100],
            "High":[101],
            "Low":[99],
            "Close":[100],
            "Volume":[1000],
        }
    )

    cleaned = clean_market_data(data)

    assert isinstance(cleaned,pd.DataFrame)


def test_original_dataframe_not_modified():

    data = pd.DataFrame(
        {
            "Open":[100],
            "High":[101],
            "Low":[99],
            "Close":[100],
            "Volume":[1000],
        }
    )

    cleaned = clean_market_data(data)

    assert cleaned is not data


def test_duplicate_rows_removed():

    data = pd.DataFrame(
        {
            "Open":[100,100],
            "High":[101,101],
            "Low":[99,99],
            "Close":[100,100],
            "Volume":[1000,1000],
        }
    )

    cleaned = clean_market_data(data)

    assert len(cleaned)==1