import pandas as pd


def add_rolling_group_mean(df, group_col, value_col, window=3, out_col="rolling_mean"):
    if df.empty or group_col not in df.columns or value_col not in df.columns or window <= 0:
        return pd.DataFrame()
    result = df.copy()
    rolled = (
        result.groupby(group_col, sort=False)[value_col]
        .rolling(window=window, min_periods=1)
        .mean()
        .reset_index(level=0, drop=True)
    )
    result[out_col] = rolled.reindex(result.index)
    return result