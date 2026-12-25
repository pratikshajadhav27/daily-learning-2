import pandas as pd


def add_dense_rank_per_group(df, group_col, value_col, ascending=False, out_col="dense_rank"):
    if df.empty or group_col not in df.columns or value_col not in df.columns:
        return pd.DataFrame()
    result = df.copy()
    values = pd.to_numeric(result[value_col], errors="coerce")
    result[out_col] = (
        values.groupby(result[group_col], sort=False)
        .rank(method="dense", ascending=ascending)
        .astype("Int64")
    )
    return result