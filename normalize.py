import re
import pandas as pd


def normalize_column_names(df):
    if df.empty and len(df.columns) == 0:
        return df.copy()
    seen = {}
    cleaned = []
    for col in df.columns:
        base = re.sub(r"[^0-9a-zA-Z]+", "_", str(col).strip().lower()).strip("_") or "col"
        count = seen.get(base, 0)
        seen[base] = count + 1
        cleaned.append(base if count == 0 else f"{base}_{count + 1}")
    result = df.copy()
    result.columns = cleaned
    return result