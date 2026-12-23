import pandas as pd


def keep_latest_per_key(df, key_cols, order_col):
    if df.empty or not key_cols or order_col not in df.columns:
        return pd.DataFrame()
    valid_keys = [col for col in key_cols if col in df.columns]
    if not valid_keys:
        return pd.DataFrame()
    ordered = df.sort_values(by=order_col, ascending=False)
    return ordered.drop_duplicates(subset=valid_keys, keep="first").reset_index(drop=True)