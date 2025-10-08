import src.config as config
from src.utils.io import save_jsonl
from src.utils.logging import logger
from src.ingestion.sources.dummy import generate
from src.config import settings

def main():
    rows = generate(settings.SOURCE_LIMIT)
    save_jsonl(rows, config.RAW_DIR / "reviews_dummy.jsonl")
    logger.info(f"Generated {len(rows)} rows")

if __name__ == "__main__":
    main()