import pandas as pd


def summarize_group_metrics(df, group_col, entity_col, value_col):
    required = {group_col, entity_col, value_col}
    if df.empty or not required.issubset(df.columns):
        return pd.DataFrame()
    values = pd.to_numeric(df[value_col], errors="coerce")
    temp = df.assign(_numeric_val=values)
    summary = (
        temp.groupby(group_col, as_index=False)
        .agg(
            row_count=(entity_col, "size"),
            unique_entities=(entity_col, "nunique"),
            avg_value=("_numeric_val", "mean"),
        )
    )
    return summary