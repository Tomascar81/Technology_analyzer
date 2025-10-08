import pandas as pd
from src.config import RAW_DIR, PROCESSED_DIR
from src.utils.io import load_jsonl, save_df
from src.features.text_clean import add_features
from src.features.aspects_mining import apply_aspects
from src.utils.logging import logger


def main():
    infile = RAW_DIR / "reviews_dummy.jsonl"
    rows = load_jsonl(infile)
    df = pd.DataFrame(rows)

# Limpieza / features
    df = add_features(df)
    df = apply_aspects(df)

    df["dt"] = pd.to_datetime(df["date"]) # para consultas por período

    outfile = PROCESSED_DIR / "reviews_processed.csv"
    save_df(df, outfile)
    logger.info("ETL local completado")


if __name__ == "__main__":
    main()