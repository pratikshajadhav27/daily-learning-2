import pandas as pd


def top_n_per_group(df, group_col, score_col, n=2):
    if df.empty or group_col not in df.columns or score_col not in df.columns or n <= 0:
        return pd.DataFrame()
    sorted_df = df.sort_values(by=score_col, ascending=False)
    return sorted_df.groupby(group_col, as_index=False).head(n).reset_index(drop=True)