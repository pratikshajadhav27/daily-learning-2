import pandas as pd


def interpolate_group_series(df, group_col, value_col, out_col="interpolated_val"):
    if df.empty or group_col not in df.columns or value_col not in df.columns:
        return pd.DataFrame()
    result = df.copy()
    values = pd.to_numeric(result[value_col], errors="coerce")
    result[out_col] = (
        values.groupby(result[group_col], sort=False)
        .transform(lambda s: s.interpolate(method="linear", limit_direction="both"))
    )
    return result