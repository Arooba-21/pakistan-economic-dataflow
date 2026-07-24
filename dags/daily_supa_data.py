# sync_to_supabase.py
import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()

local_engine = create_engine(
    f"postgresql://postgres:{os.getenv('DB_PASSWORD')}@host.docker.internal:5432/pakistan_economics"
)
supabase_engine = create_engine(os.getenv("SUPABASE_URL"))

MARTS_TABLES = ["exchange_summary", "fuel_analysis", "gdp_growth", "gold_pkr_summary", "government_debt_summary", "inflation_summary", "trade_summary","unemployment_rate"]  # apne actual marts table names dalo

for table in MARTS_TABLES:
    df = pd.read_sql(f"SELECT * FROM marts.{table}", local_engine)
    df.to_sql(table, supabase_engine, schema="marts", if_exists="replace", index=False)
    print(f"Synced {table}: {len(df)} rows")

