import pandas as pd


def filter_frequent_groups(df, group_col, min_rows=2):
    if df.empty or group_col not in df.columns or min_rows <= 0:
        return pd.DataFrame()
    counts = df.groupby(group_col, dropna=False)[group_col].transform("size")
    return df.loc[counts >= min_rows].reset_index(drop=True)