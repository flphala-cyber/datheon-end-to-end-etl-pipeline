
# Datheon End-to-End ETL Pipeline

An end-to-end Python ETL project demonstrating web scraping, data cleaning, transformation, SQLite database loading, UPSERT operations and automated testing.

## Project Overview

This project extracts book information from the Books to Scrape demonstration website, transforms the extracted records into a structured dataset, and loads the results into a SQLite database.

The pipeline follows three main stages:

1. Extract – collect book information using Requests and BeautifulSoup.
2. Transform – clean and validate records using Pandas.
3. Load – store records in SQLite using UPSERT operations.

## Technology Stack

- Python
- Requests
- BeautifulSoup
- Pandas
- SQLite
- Pytest
- GitHub Actions
- Jupyter Notebook

## Architecture

```text
Books to Scrape Website
          |
          v
    Web Scraper
          |
          v
   Raw Book Records
          |
          v
    Transformer
          |
          v
  Cleaned DataFrame
          |
          v
   Database Loader
          |
          v
    SQLite Database
```

## Repository Structure

```text
datheon-end-to-end-etl-pipeline/
│
├── notebooks/
│   └── Scheduled_End_to_End_ETL_Pipeline_CLEAN.ipynb
│
├── src/
│   ├── __init__.py
│   ├── scraper.py
│   ├── transformer.py
│   ├── database_loader.py
│   └── main.py
│
├── tests/
│   ├── test_scraper.py
│   ├── test_transformer.py
│   └── test_database_loader.py
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/flphala-cyber/datheon-end-to-end-etl-pipeline.git
```

Navigate into the project:

```bash
cd datheon-end-to-end-etl-pipeline
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the ETL Pipeline

From the repository root:

```bash
python src/main.py
```

The pipeline extracts up to three pages of book records, transforms the data and loads it into:

```text
data/etl_warehouse.db
```

The database directory is created automatically.

## Run Automated Tests

Execute:

```bash
pytest -v
```

The tests cover:

- Web scraper extraction.
- Product identifier generation.
- Data cleaning and transformation.
- Duplicate record handling.
- SQLite database loading.
- UPSERT functionality.
- Empty dataset handling.

GitHub Actions is configured to run the tests automatically on pushes and pull requests to the main branch.

## Previous Notebook Execution Results

The original notebook reported the following execution results:

- 60 books extracted across 3 pages.
- 60 records transformed.
- 60 records loaded during the initial database load.
- 60 existing records updated during a subsequent UPSERT run.
- No duplicate primary keys reported.

These are results reported by the notebook execution, not yet independently verified against the modular scripts.

## Learning Outcomes

This project demonstrates practical experience in:

- Building reusable Python ETL modules.
- Extracting data from web pages.
- Cleaning and standardising datasets.
- Creating unique product identifiers.
- Loading structured data into relational databases.
- Implementing idempotent database loading with UPSERT.
- Writing automated tests.
- Documenting and version-controlling a data engineering project.

## Author

Frans Phala

Microsoft Certified: Fabric Data Engineer Associate (DP-700)

GitHub: https://github.com/flphala-cyber

LinkedIn: https://www.linkedin.com/in/frans-phala-4a5269297/
```

