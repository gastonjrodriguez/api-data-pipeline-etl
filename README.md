# API Data Pipeline

A Python-based pipeline that consumes an API, transforms order data, and generates outputs in Parquet format, including partitioned datasets for analysis.

## Project Objectives

- Extract data from a REST API.
- Transform and enrich e-commerce orders.
- Validate basic data quality.
- Save results in analysis-ready format.

## Architecture

**ETL Batch**
- Extract: HTTP calls featuring retries and error handling.
- Transform: Data cleaning, type casting, and enrichment.
- Load: Persistence in Parquet format (both partitioned and consolidated).

## Requirements

- Python 3.9+
- Libraries:
  - requests
  - pandas
  - pyarrow (o fastparquet)
  - python-dotenv

```
pip install requests pandas pyarrow python-dotenv
```

## Configuration

The `config.py` file in the project root manages variables loaded from `.env` (note: the `.env` file should not be uploaded to the repository).
A `.env.example` file has been included for reference.

## Execution

```
python main.py
```

## Author

Gaston Rodriguez
