import pandas as pd


def unpivot_metrics_long(df, id_cols, value_cols, var_name="metric", value_name="value"):
    if df.empty or not id_cols or not value_cols:
        return pd.DataFrame()
    missing_ids = [col for col in id_cols if col not in df.columns]
    missing_vals = [col for col in value_cols if col not in df.columns]
    if missing_ids or missing_vals:
        return pd.DataFrame()
    return df.melt(
        id_vars=list(id_cols),
        value_vars=list(value_cols),
        var_name=var_name,
        value_name=value_name,
    )