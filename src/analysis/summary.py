import pandas as pd

def generate_summary(data: pd.DataFrame) -> dict:
    rows = len(data)
    columns = len(data.columns)
    start_date = data.index.min()
    end_date = data.index.max()
    missing_values = data.isnull().sum().sum()
    duplicate_rows = data.duplicated().sum()
    return {
    "rows": rows,
    "columns": columns,
    "start_date": start_date,
    "end_date": end_date,
    "missing_values": missing_values,
    "duplicate_rows": duplicate_rows,
}