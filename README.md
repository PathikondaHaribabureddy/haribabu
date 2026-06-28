# Data Engineering Project

Minimal Python data engineering scaffold: ETL package, sample data, tests, Dockerfile, and CI.

Usage:

1. Create virtualenv and install:

```bash
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
```

2. Run ETL locally:

```bash
.venv\Scripts\python -m etl.main data/sample.csv data/output.parquet
```

3. Run tests:

```bash
.venv\Scripts\pytest -q
```
# haribabu
Haribabu Usage
