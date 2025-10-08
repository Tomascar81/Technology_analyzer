import re
import pandas as pd

ASPECT_LEXICON = {
"battery": ["batería", "battery", "mah", "dura"],
"screen": ["pantalla", "display", "nítida", "brillo"],
"performance": ["rendimiento", "rápido", "lag", "fluido"],
"build": ["construcción", "calidad", "frágil", "materiales"],
"software": ["software", "bug", "actualización", "app"],
}


def extract_aspects(text: str) -> list[str]:
    text = text.lower()
    hits = []
    for asp, kws in ASPECT_LEXICON.items():
        if any(re.search(rf"\b{k}\b", text) for k in kws):
            hits.append(asp)
    return hits


def apply_aspects(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["aspects"] = df["text"].astype(str).apply(extract_aspects)
    return df