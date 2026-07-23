import os
from dotenv import load_dotenv
import requests
import pandas as pd
from sqlalchemy import create_engine

load_dotenv()
# Database connection
db_password = os.getenv("DB_PASSWORD")
engine = create_engine(f"postgresql://postgres:{db_password}@host.docker.internal:5432/pakistan_economics")

api_key = os.getenv("GOLD_RATE_API_KEY")
url = "https://www.goldapi.io/api/XAU/USD"
headers = {
    "x-access-token": api_key,
    "Content-Type": "application/json"
}
response = requests.get(url, headers=headers)
data = response.json()
print(data)

df = pd.DataFrame([{
    'date': pd.Timestamp.now().strftime('%Y-%m-%d'),
    'metal': 'XAU',
    'currency': 'USD',
    'price_usd': data.get('price'),
    'open_price': data.get('open_price'),
    'high_price': data.get('high_price'),
    'low_price':  data.get('low_price'),
    'fetched_at': pd.Timestamp.now()
}])

df.to_sql('gold_prices', engine, schema='raw', if_exists='append', index=False)
print(f"Gold price loaded: ${data.get('price')} per oz")
