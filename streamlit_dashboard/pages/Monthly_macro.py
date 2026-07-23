import streamlit as st
import pandas as pd
import sys
import os
from streamlit_autorefresh import st_autorefresh

st_autorefresh(interval=1800000, key="macro_refresh") 
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from db_connection import get_engine

st.set_page_config(page_title="Monthly Macro", layout="wide")
st.title("Monthly / Yearly Macro Data")

engine = get_engine()

MART_TABLES = {
    "GDP Growth": "gdp_growth",
    "Inflation": "inflation_summary",
    "Unemployment": "unemployment_rate",
    "Trade (Exports/Imports)": "trade_summary",
    "Government Debt": "government_debt_summary",
}


def find_date_column(df):
    for col in df.columns:
        if "date" in col.lower() or "year" in col.lower() or "period" in col.lower():
            return col
    return df.columns[0]


def render_mart(label, table_name):
    st.subheader(label)

    df = pd.read_sql(f"SELECT * FROM marts.{table_name}", engine)

    if df.empty:
        st.warning("No data found in this table yet.")
        return

    date_col = find_date_column(df)
    df = df.sort_values(date_col)

    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    if date_col in numeric_cols:
        numeric_cols.remove(date_col)

    if numeric_cols:
        selected_metric = st.selectbox(
            "Select metric to chart", numeric_cols, key=f"metric_{table_name}"
        )
        st.line_chart(df.set_index(date_col)[selected_metric])

        latest = df.iloc[-1]
        col1, col2 = st.columns(2)
        col1.metric(f"Latest {selected_metric}", f"{latest[selected_metric]:.2f}")
        col2.metric("As of", str(latest[date_col]))

        if "is_forecast" in df.columns and bool(latest["is_forecast"]):
            st.warning("⚠️ This is a forecasted value, not an actual reported figure.")

    st.dataframe(df.sort_values(date_col, ascending=False), use_container_width=True)


tabs = st.tabs(list(MART_TABLES.keys()))

for tab, (label, table_name) in zip(tabs, MART_TABLES.items()):
    with tab:
        render_mart(label, table_name)