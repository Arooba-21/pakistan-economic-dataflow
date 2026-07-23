import os
from dotenv import load_dotenv
import requests
import pandas as pd
from sqlalchemy import create_engine

load_dotenv()
# Database connection
db_password = os.getenv("DB_PASSWORD")
engine = create_engine(f"postgresql://postgres:{db_password}@host.docker.internal:5432/pakistan_economics")

url = "https://api.worldbank.org/v2/country/PAK/indicator/NE.EXP.GNFS.CD?format=json&per_page=1000"
response = requests.get(url)
data = response.json()
records= data[1]

df = pd.DataFrame([{
    'year':r["date"],
    'export_usd':r["value"],
    'country': r["countryiso3code"],
    'fetched_at': pd.Timestamp.now()
}
     for r in records
])

print(df.head())
df.to_sql('exports', engine, schema='raw', if_exists='append', index=False)
print(f"Rows loaded: {len(df)}")
