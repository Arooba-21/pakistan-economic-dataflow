import streamlit as st

# 1. Page Configuration
st.set_page_config(
    page_title="Pakistan Economics Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------
# Header Section
# ---------------------------------------------------------
st.title("Pakistan Economics Dashboard")
st.markdown(
    "An end-to-end Data Engineering pipeline for real-time market insights and macroeconomic analysis."
)

st.divider()

# ---------------------------------------------------------
# Overview Metrics
# ---------------------------------------------------------
st.subheader("At a Glance")

c1, c2, c3, c4 = st.columns(4)
c1.metric(label="Daily Datasets", value="3", delta="Automated")
c2.metric(label="Macro Indicators", value="5", delta="Monthly Sync")
c3.metric(label="Airflow Pipelines", value="2 DAGs")
c4.metric(label="Data Store", value="PostgreSQL", delta="dbt Models")

st.divider()

# ---------------------------------------------------------
# Data Pipeline Architecture
# ---------------------------------------------------------
st.subheader("Data Pipeline Architecture")

st.code(
    """
[ Data Sources ]        --->   [ Ingestion & ETL ]   --->   [ Warehouse & Modeling ]   --->   [ Orchestration ]   --->   [ Presentation ]
- Web Scraping / APIs           - Python Scripts             - PostgreSQL DB                   - Apache Airflow           - Streamlit App
- World Bank / Data Portals                                  - dbt Models                      - Docker Containers
    """,
    language="text"
)

st.divider()

# ---------------------------------------------------------
# Pipeline Breakdown
# ---------------------------------------------------------
left, right = st.columns(2)

with left:
    st.subheader("Daily Market Pipeline")
    st.markdown("""
    - **Gold Rates** (Local & International)
    - **Fuel Prices** (Petrol, Diesel, Kerosene)
    - **Exchange Rates** (USD, EUR, GBP to PKR)

    * **Schedule:** Daily via Airflow
    * **DAG:** `daily_market_pipeline`
    """)

with right:
    st.subheader("Monthly / Yearly Macro Pipeline")
    st.markdown("""
    - **GDP Growth Rate**
    - **Inflation Rate** (CPI)
    - **Unemployment Rate**
    - **Trade Balance** (Exports / Imports)
    - **Government Debt**

    * **Schedule:** Monthly via Airflow
    * **DAG:** `monthly_macro_pipeline`
    """)

st.divider()

# ---------------------------------------------------------
# Tech Stack Section
# ---------------------------------------------------------
st.subheader("Tech Stack")

st.markdown("""
| Component | Technology | Role |
| :--- | :--- | :--- |
| **Language** | Python | Web Scraping, Data Processing |
| **Database** | PostgreSQL | Data Warehousing & Storage |
| **Transformation** | dbt | Data Modeling, Staging & Analytics |
| **Orchestration** | Apache Airflow | Workflow Scheduling & Pipeline Automation |
| **Containerization** | Docker | Container Deployment & Infrastructure |
| **Visualization** | Streamlit | Interactive Portfolio UI |
""")

st.divider()

st.success("Navigation: Use the sidebar on the left to explore the detailed Daily Market and Monthly Macro dashboards.")