import pandas as pd
from src.features.registry import generate_feature_matrix

def create_target(
    data: pd.DataFrame,
) -> pd.Series:
    future_close = data["Close"].shift(-1)

    target = (
        future_close
        > data["Close"]
    ).astype(int)

    return target
def prepare_dataset(
    data: pd.DataFrame,
):
    """
    Prepare the dataset for machine learning.
    Parameters - data : pd.DataFrame
    Returns - tuple
    Feature matrix (X) and target (y).
    """
# Step 1 - Generate feature matrix.
# Step 2 - Create prediction target.
# Step 3 - Add target to dataframe.
# Step 4 - Remove rows containing missing values.
# Step 5 - Split features and target.
# Step 6 - Return X and y.

    features = generate_feature_matrix(data)
    target = create_target(data)
    features["Target"] = target
    features = features.dropna()
    X = features.drop(
    columns="Target"
)
    y = features["Target"]
    return X, y