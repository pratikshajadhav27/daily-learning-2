import pandas as pd


def add_group_pct_change(df, group_col, value_col, out_col="pct_change"):
    if df.empty or group_col not in df.columns or value_col not in df.columns:
        return pd.DataFrame()
    result = df.copy()
    values = pd.to_numeric(result[value_col], errors="coerce")
    result[out_col] = values.groupby(result[group_col], sort=False).pct_change() * 100.0
    return result