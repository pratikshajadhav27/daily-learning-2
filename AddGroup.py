import pandas as pd


def add_group_share_pct(df, group_col, value_col, out_col="share_pct"):
    if df.empty or group_col not in df.columns or value_col not in df.columns:
        return pd.DataFrame()
    result = df.copy()
    group_totals = result.groupby(group_col)[value_col].transform("sum")
    result[out_col] = (result[value_col] / group_totals.replace(0, float("nan"))) * 100.0
    return result