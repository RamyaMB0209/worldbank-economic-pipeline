# World Bank Economic Intelligence Pipeline

## Project Overview

This project builds an end-to-end data pipeline using the World Bank Open Data API. Economic indicators are extracted using Python, cleaned and transformed using Pandas, stored in SQLite, and analyzed using SQL queries.

The goal is to demonstrate practical data engineering and analytics skills using publicly available economic data.

## Indicators

The pipeline currently extracts the following indicators for India:

* GDP (Current US$)
* Population
* Inflation
* Unemployment

## Data Source

World Bank Open Data API

https://api.worldbank.org

## Technologies Used

* Python
* Requests
* Pandas
* SQLite
* SQL

## Pipeline Workflow

1. Extract indicator data from the World Bank API
2. Parse JSON responses
3. Clean and transform data using Pandas
4. Store indicator datasets as CSV files
5. Load data into SQLite tables
6. Create a consolidated master table
7. Perform SQL-based analysis

## Project Structure

worldbank-economic-pipeline/

├── data/

│   ├── worldbank.db

│   ├── india_gdp_clean.csv

│   ├── india_population_clean.csv

│   ├── india_inflation_clean.csv

│   └── india_unemployment_clean.csv

├── src/

│   └── extract.py

├── README.md

└── requirements.txt

## Sample Output

Master table structure:

| year | indicator    | value |
| ---- | ------------ | ----- |
| 2024 | gdp          | ...   |
| 2024 | population   | ...   |
| 2024 | inflation    | ...   |
| 2024 | unemployment | ...   |

## Future Enhancements

* Add additional economic indicators
* Support multiple countries
* Create visualizations and dashboards
* Automate scheduled data refreshes
