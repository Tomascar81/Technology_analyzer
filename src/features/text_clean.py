import re
import pandas as pd


def basic_clean(s: str) -> str:
    s = s.lower()
    s = re.sub(r"\s+", " ", s)
    s = s.strip()
    return s


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["text_clean"] = df["text"].astype(str).apply(basic_clean)
    df["is_neg"] = (df["rating"] <= 2).astype(int)
    df["is_pos"] = (df["rating"] >= 4).astype(int)
    return df