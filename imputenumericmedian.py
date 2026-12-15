import pandas as pd


def impute_numeric_with_median(df, cols):
    if df.empty or not cols:
        return pd.DataFrame()
    valid_cols = [c for c in cols if c in df.columns]
    result = df.copy()
    for col in valid_cols:
        result[col] = result[col].fillna(result[col].median())
    return result