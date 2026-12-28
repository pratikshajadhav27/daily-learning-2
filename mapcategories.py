import pandas as pd


def map_categories_with_default(df, col, mapping, default="Other", out_col="mapped_label"):
    if df.empty or col not in df.columns or not isinstance(mapping, dict):
        return pd.DataFrame()
    result = df.copy()
    result[out_col] = result[col].map(mapping).fillna(default)
    return result