import pandas as pd


def assign_quantile_buckets(df, col, q=4, out_col="quantile_bucket"):
    if df.empty or col not in df.columns or q < 2:
        return pd.DataFrame()
    result = df.copy()
    values = pd.to_numeric(result[col], errors="coerce")
    result[out_col] = pd.qcut(values, q=q, duplicates="drop")
    return result