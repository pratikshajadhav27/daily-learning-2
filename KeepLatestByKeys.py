import pandas as pd


def keep_latest_by_keys(df, key_cols, order_col):
    if df.empty or not key_cols or order_col not in df.columns:
        return pd.DataFrame()
    keys = list(key_cols)
    if not set(keys).issubset(df.columns):
        return pd.DataFrame()
    ordered = df.copy()
    ordered["_order_key"] = pd.to_datetime(ordered[order_col], errors="coerce")
    if ordered["_order_key"].isna().all():
        ordered["_order_key"] = pd.to_numeric(ordered[order_col], errors="coerce").fillna(ordered[order_col])
    deduped = (
        ordered.sort_values(by="_order_key", ascending=True, na_position="first")
        .drop_duplicates(subset=keys, keep="last")
        .drop(columns=["_order_key"])
    )
    return deduped.reset_index(drop=True)