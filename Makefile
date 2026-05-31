.PHONY: setup ingest_olist ingest_paysim week2 tableau tableau_open

setup:
	python -m venv .venv
	@echo "Activate venv then run: pip install -r requirements.txt"

ingest_olist:
	python -m src.ingest.olist

ingest_paysim:
	python -m src.ingest.paysim

week2:
	python -m src.pipelines.week2

tableau:
	./scripts/run_week2.sh

tableau_open:
	./scripts/open_tableau_package.sh
