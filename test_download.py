from src.data.download import download_stock_data

data = download_stock_data(
    ticker="NVDA",
    start_date="2015-01-01",
    end_date=None,
    interval="1d"
)

print(data.head())

print(data.shape)
