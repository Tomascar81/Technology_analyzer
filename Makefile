.PHONY: setup ingest etl train api dashboard fmt

setup:
	python -m venv .venv && . .venv/bin/activate && pip install -U pip && pip install -r requirements.txt

ingest:
	. venv/bin/activate && python -m src.ingestion.run_ingest

etl:
	. venv/bin/activate && python -m src.pipelines.etl_local

load_bq:
	. venv/bin/activate && python -m src.warehouse.load_to_bq

train:
	. venv/bin/activate && python -m src.models.train_sentiment

api:
	. venv/bin/activate && uvicorn src.api.main.py:app --reload --port 8000

dashboard:
	. venv/bin/activate && streamlit run src.dashboard.app

fmt:
	. venv/bin/activate && python -m pip install ruff black && ruff check . --fix && black .