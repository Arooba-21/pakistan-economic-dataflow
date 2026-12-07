# 🇵🇰 Pakistan Economic Dashboard

An end-to-end Data Engineering pipeline and interactive dashboard designed to extract, transform, orchestrate, and visualize Pakistan's key economic indicators daily and monthly.

## Why this project
Exchange rates, gold prices, fuel prices and macro indicators sit on different websites and APIs. This pipeline collects them on a schedule, cleans them, stores them in PostgreSQL, and shows them in one dashboard.

## Tech Stack & Tools

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-00599C?style=flat&logo=python&logoColor=white)
![Apache Airflow](https://img.shields.io/badge/Apache%20Airflow-017CEE?style=flat-square&logo=Apache%20Airflow&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Supabase](https://img.shields.io/badge/Supabase-3ECF8E?style=flat&logo=supabase&logoColor=white)
![dbt](https://img.shields.io/badge/dbt-FF694B?style=flat-square&logo=dbt&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=Streamlit&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)

| Layer | Technology |
| --- | --- |
| **Language** | Python 3.x (`pandas`, `requests`, `BeautifulSoup`, `SQLAlchemy`) |
| **Database** | PostgreSQL / Supabase |
| **Transformation** | dbt (`dbt-postgres`) |
| **Orchestration** | Apache Airflow 2.8.0 (Dockerized) |
| **Visualization** | Streamlit |
| **Containerization** | Docker & Docker Compose |

##  Architecture

```text
APIs & Web Scraping 
       │
       ▼
Python Extractors ──► PostgreSQL / Supabase (Raw Storage)
                                                     │
                                                     ▼
Streamlit Dashboard ◄── Marts ◄── dbt ◄── Staging (Clean & Deduplicate)
                                                     ▲
                                                     │
                                        Apache Airflow (Orchestrator)

```

---

##  Data Pipelines

### Daily Market Pipeline

* **Exchange Rates:** PKR conversion vs. USD, EUR, GBP, AED, SAR, CNY, INR, JPY (*ExchangeRate-API*)
* **Gold Prices:** Ounce and local conversions in PKR (*GoldAPI.io*)
* **Fuel Prices:** Petrol, High-Speed Diesel, LDO, SKO, JP-1 (*Scraped via PSO*)

### Monthly Macro Pipeline

* **GDP Growth Rate:** Historical & projected annual growth (*IMF DataMapper API*)
* **Inflation Rate (CPI):** Consumer Price Index updates (*IMF*)
* **Unemployment Rate:** Labor force metrics (*IMF*)
* **Trade Balance:** Total Exports & Imports (*World Bank API*)
* **Government Debt:** Total debt as % of GDP (*IMF / World Bank*)

## Project Structure

```text
.
├── dags/                          # Airflow DAGs
│   ├── daily_schedule_file.py
│   └── monthly_schedule_file.py
├── models/                        # dbt Models
│   ├── staging/                   # Data cleaning & type-casting
│   │   ├── schema.yml
│   │   ├── sources.yml
│   │   ├── stg_exchange_rates.sql
│   │   ├── stg_exports.sql
│   │   ├── stg_fuel_prices.sql
│   │   ├── stg_gdp_growth.sql
│   │   ├── stg_gold_prices.sql
│   │   ├── stg_government_debt.sql
│   │   ├── stg_imports.sql
│   │   ├── stg_inflation.sql
│   │   └── stg_unemployment.sql
│   └── marts/                     # Business-ready analytics tables
│       ├── exchange_summary.sql
│       ├── fuel_analysis.sql
│       ├── gdp_growth.sql
│       ├── gold_pkr_summary.sql
│       ├── government_debt_summary.sql
│       ├── inflation_summary.sql
│       ├── trade_summary.sql
│       └── unemployment_rate.sql
├── scripts/                       # Python ingestion & scraping scripts
├── streamlit_dashboard/           # Streamlit Frontend Application
│   ├── pages/
│   │   ├── Daily_market.py
│   │   └── Monthly_macro.py
│   ├── app.py
│   └── db_connection.py
├── docker-compose.yaml
├── dbt_project.yml
├── requirements.txt
├── .env.example
└── README.md

```

---

## Setup & Installation

### 1. Prerequisites

Ensure you have **Docker**, **Docker Compose**, and **Python 3.9+** installed on your system.

### 2. Clone the Repository

```bash
git clone https://github.com/Arooba-21/pakistan-economic-dataflow.git
cd pakistan-economic-dataflow
```

### 3. Environment Configuration

Create a `.env` file from the provided example:

```bash
cp .env.example .env

```

*Fill in your database credentials and API keys in `.env`.*

### 4. Run Apache Airflow

Start the orchestrator containerized services:

```bash
docker compose up -d

```

### 5. Run Data Transformations (dbt)

```bash
dbt deps
dbt run
dbt test

```

### 6. Launch Streamlit Application

```bash
streamlit run streamlit_dashboard/app.py


```

## Next steps (not built yet)
Idempotent loads, handling of late-arriving data, change data capture.


## Data quality and design choices
- Duplicates are removed in the staging layer (DISTINCT ON)
- Safe division with NULLIF
- dbt tests, including a composite uniqueness test from dbt_utils
- Raw tables are append-only, so history is kept
- Credentials stay in .env, not in code
