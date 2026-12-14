# Automated End-to-End ETL Pipeline Using Python and SQL

## Project Overview

This project demonstrates an end-to-end data engineering workflow using Python, web scraping, data transformation, data quality validation and SQLite database integration.

The pipeline extracts book data from the Books to Scrape website, standardises the extracted records, validates data quality and loads the results into a relational database.

It also demonstrates repeatable database loading using UPSERT logic.

## Project Objectives

- Automate multi-page web data extraction.
- Clean and standardise raw data.
- Transform prices and categorical ratings into structured formats.
- Validate data quality and identify duplicate records.
- Load processed data into SQLite.
- Test repeat execution and database UPSERT behaviour.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Pipeline development |
| Requests | HTTP requests |
| BeautifulSoup | HTML parsing |
| Pandas | Data cleaning and transformation |
| SQLAlchemy | Database integration |
| SQLite | Relational data storage |
| Jupyter Notebook / Google Colab | Development and execution |

## ETL Architecture

**1. Extract**
- Connect to Books to Scrape.
- Retrieve book information across multiple pages.
- Extract titles, prices, ratings and product details.

**2. Transform**
- Clean currency characters.
- Convert prices into numeric values.
- Standardise categorical ratings into integers.
- Validate records and identify duplicates.

**3. Load**
- Create the SQLite database.
- Load transformed records into the destination table.
- Apply UPSERT logic to handle existing records.

**4. Validate**
- Check record counts.
- Check duplicate primary keys.
- Verify database loading.
- Test repeated execution.

## Reported Execution Results

The submitted Google Colab execution reported:

| Metric | Result |
|---|---:|
| Books extracted | 60 |
| Pages processed | 3 |
| Records transformed | 60 |
| Initial database load | 60 |
| Records updated on second run | 60 |
| Final database records | 60 |
| Duplicate primary keys | 0 |

These figures describe the reported execution and should be reproducible when the notebook is run with the same source and configuration.

## Repository Structure

```text
datheon-end-to-end-etl-pipeline/
│
├── README.md
├── .gitignore
│
└── notebooks/
    └── Scheduled_End_to_End_ETL_Pipeline_CLEAN.ipynb
```

Additional Python scripts, tests and documentation can be added as the project is modularised.

## Installation

Install the required packages:

```bash
pip install requests beautifulsoup4 pandas sqlalchemy
```

SQLite is included with standard Python installations.

## Running the Project

1. Open the notebook in Google Colab or Jupyter Notebook.
2. Install the required dependencies.
3. Run the notebook from the first cell to the last.
4. Review the extraction and transformation outputs.
5. Inspect the SQLite database.
6. Run the pipeline again to test UPSERT behaviour.

## Data Source

Books to Scrape: https://books.toscrape.com/

This is a demonstration website intended for web scraping practice.

## Learning Outcomes

This project demonstrates practical skills in:

- Python programming
- Web scraping
- ETL pipeline development
- Data cleaning and transformation
- Data quality validation
- SQL and SQLite database operations
- UPSERT and idempotency testing

## Author

**Frans Phala**

Microsoft Certified: Fabric Data Engineer Associate (DP-700)

GitHub: https://github.com/flphala-cyber

---

*Developed as part of a practical data engineering portfolio and Datheon proof-of-work submission.*
