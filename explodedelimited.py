import pandas as pd


def explode_delimited_column(df, col, sep=","):
    if df.empty or col not in df.columns or not sep:
        return pd.DataFrame()
    result = df.copy()
    tokens = result[col].fillna("").astype(str).str.split(sep)
    result[col] = [[t.strip() for t in row if t.strip()] for row in tokens]
    exploded = result.explode(col, ignore_index=True)
    return exploded[exploded[col].notna() & (exploded[col] != "")].reset_index(drop=True)