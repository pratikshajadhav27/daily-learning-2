import pandas as pd


def bucket_column_values(df, value_col, bins, labels, out_col="tier"):
    if df.empty or value_col not in df.columns or len(bins) - 1 != len(labels):
        return pd.DataFrame()
    result = df.copy()
    values = pd.to_numeric(result[value_col], errors="coerce")
    result[out_col] = pd.cut(values, bins=bins, labels=labels, include_lowest=True)
    return result