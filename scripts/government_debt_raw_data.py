import os
from dotenv import load_dotenv
import requests
import pandas as pd
from sqlalchemy import create_engine

load_dotenv()
# Database connection
db_password = os.getenv("DB_PASSWORD")
engine = create_engine(f"postgresql://postgres:{db_password}@host.docker.internal:5432/pakistan_economics")

url = "https://www.imf.org/external/datamapper/api/v1/GGXWDG_NGDP/PAK"
response = requests.get(url)
data = response.json()
pak_data = data["values"]["GGXWDG_NGDP"]["PAK"]

df = pd.DataFrame([{
    'year':year,
    'government_debt_rate':value,
    'country': 'PAK',
    'fetched_at': pd.Timestamp.now()
}
     for year,value in pak_data.items()
])

print(df.head())
df.to_sql('government_debt', engine, schema='raw', if_exists='append', index=False)
print(f"Rows loaded: {len(df)}")
