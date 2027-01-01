import pandas as pd


def filter_rows_by_date_range(df, date_col, start_date, end_date):
    if df.empty or date_col not in df.columns:
        return pd.DataFrame()
    dates = pd.to_datetime(df[date_col], errors="coerce")
    start = pd.to_datetime(start_date, errors="coerce")
    end = pd.to_datetime(end_date, errors="coerce")
    if pd.isna(start) or pd.isna(end) or start > end:
        return pd.DataFrame()
    mask = dates.between(start, end, inclusive="both")
    return df.loc[mask.fillna(False)].reset_index(drop=True)