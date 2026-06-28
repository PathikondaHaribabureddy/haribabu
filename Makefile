PYTHON=python
VENV=.venv

.PHONY: install test run docker-build

install:
	$(PYTHON) -m venv $(VENV)
	$(VENV)\Scripts\pip install --upgrade pip
	$(VENV)\Scripts\pip install -r requirements.txt

test:
	$(VENV)\Scripts\pytest -q

run:
	$(VENV)\Scripts\python -m etl.main data/sample.csv data/output.parquet

docker-build:
	docker build -t data-engineering-app:latest .
