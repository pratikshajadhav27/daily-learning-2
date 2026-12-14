import pandas as pd


def summarize_by_category(df, group_col, value_col):
    if df.empty or group_col not in df.columns or value_col not in df.columns:
        return pd.DataFrame()
    return (
        df.groupby(group_col, as_index=False)[value_col]
        .agg(total="sum", average="mean", count="count")
    )