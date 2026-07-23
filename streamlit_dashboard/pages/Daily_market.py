import streamlit as st
import pandas as pd
import sys
import os
from streamlit_autorefresh import st_autorefresh

st_autorefresh(interval=300000, key="daily_refresh")

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from db_connection import get_engine

st.set_page_config(page_title="Daily Market", layout="wide")
st.title("Daily Market Data")

engine = get_engine()

tab1, tab2, tab3 = st.tabs(["Exchange Rate", "Gold Price", "Fuel Price"])

# ---------------- Exchange Rate ----------------
with tab1:
    st.subheader("Exchange Rate (PKR)")

    df_exchange = pd.read_sql(
        "SELECT * FROM marts.exchange_summary ORDER BY rate_date", engine
    )

    currencies = df_exchange["currency"].unique()
    selected_currency = st.selectbox("Select Currency", currencies)

    filtered = df_exchange[df_exchange["currency"] == selected_currency]

    st.line_chart(filtered.set_index("rate_date")["pkr_per_unit"])

    latest = filtered.sort_values("rate_date", ascending=False).iloc[0]
    col1, col2 = st.columns(2)
    col1.metric("Latest Rate (PKR)", f"{latest['pkr_per_unit']:.2f}")
    col2.metric("As of", str(latest["rate_date"]))

    st.dataframe(filtered.sort_values("rate_date", ascending=False), use_container_width=True)

# ---------------- Gold Price ----------------
with tab2:
    st.subheader("Gold Price (PKR)")

    df_gold = pd.read_sql(
        "SELECT * FROM marts.gold_pkr_summary ORDER BY price_date", engine
    )

    metals = df_gold["metal"].unique()
    selected_metal = st.selectbox("Select Metal", metals)

    filtered_gold = df_gold[df_gold["metal"] == selected_metal]

    st.line_chart(filtered_gold.set_index("price_date")["price_pkr"])

    latest_gold = filtered_gold.sort_values("price_date", ascending=False).iloc[0]
    col1, col2, col3 = st.columns(3)
    col1.metric("Latest Price (PKR)", f"{latest_gold['price_pkr']:.2f}")
    col2.metric("Daily Change (PKR)", f"{latest_gold['daily_change_pkr']:.2f}")
    col3.metric("Change %", f"{latest_gold['change_pct']:.2f}%")

    st.dataframe(filtered_gold.sort_values("price_date", ascending=False), use_container_width=True)

# ---------------- Fuel Price ----------------
with tab3:
    st.subheader("Fuel Price (PKR per Litre)")

    df_fuel = pd.read_sql(
        "SELECT * FROM marts.fuel_analysis ORDER BY price_date", engine
    )

    products = df_fuel["product_name"].unique()
    selected_product = st.selectbox("Select Product", products)

    filtered_fuel = df_fuel[df_fuel["product_name"] == selected_product]

    st.line_chart(filtered_fuel.set_index("price_date")["price_pkr_per_litre"])

    latest_fuel = filtered_fuel.sort_values("price_date", ascending=False).iloc[0]
    col1, col2 = st.columns(2)
    col1.metric("Latest Price (PKR/Litre)", f"{latest_fuel['price_pkr_per_litre']:.2f}")
    col2.metric("As of", str(latest_fuel["price_date"]))

    st.dataframe(filtered_fuel.sort_values("price_date", ascending=False), use_container_width=True)