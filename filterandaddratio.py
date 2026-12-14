import pandas as pd


def filter_and_add_ratio(df, min_val, num_col, den_col, out_col="ratio"):
    if df.empty or num_col not in df.columns or den_col not in df.columns:
        return pd.DataFrame()
    filtered = df[df[den_col] > min_val].copy()
    filtered[out_col] = filtered[num_col] / filtered[den_col]
    return filtered