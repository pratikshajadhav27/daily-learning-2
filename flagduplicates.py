import pandas as pd


def flag_duplicates_with_count(df, subset_cols=None):
    if df.empty:
        return pd.DataFrame()
    cols = list(subset_cols) if subset_cols else list(df.columns)
    if not set(cols).issubset(df.columns):
        return pd.DataFrame()
    result = df.copy()
    result["is_duplicate"] = result.duplicated(subset=cols, keep=False)
    result["occurrence_count"] = (
        result.groupby(cols, dropna=False, sort=False)[cols[0]].transform("size")
    )
    return result