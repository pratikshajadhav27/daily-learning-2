import pandas as pd


def top_n_per_group(df, group_col, score_col, n=3):
    required = {group_col, score_col}
    if df.empty or not required.issubset(df.columns) or n <= 0:
        return pd.DataFrame()
    scored = df.copy()
    scored["_score_num"] = pd.to_numeric(scored[score_col], errors="coerce")
    ranked = (
        scored.dropna(subset=["_score_num"])
        .sort_values(by=[group_col, "_score_num"], ascending=[True, False])
        .groupby(group_col, as_index=False, sort=False)
        .head(n)
        .drop(columns=["_score_num"])
    )
    return ranked.reset_index(drop=True)