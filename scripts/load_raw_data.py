import requests
import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

load_dotenv()

# Database connection
db_password = os.getenv("DB_PASSWORD")
engine = create_engine(f"postgresql://postgres:{db_password}@host.docker.internal:5432/pakistan_economics")

# API call 
api_key = os.getenv("EXCHANGE_RATE_API_KEY")
url = f"https://v6.exchangerate-api.com/v6/{api_key}/latest/USD"
response = requests.get(url)
data = response.json()

if data.get("result") != "success":
    raise Exception(f"API Error: {data.get('error-type')}")

# Transform
currencies = ['PKR', 'EUR', 'GBP', 'AED', 'SAR', 'CNY', 'INR', 'JPY']
rates = data['conversion_rates']

df = pd.DataFrame([{
    'date': pd.Timestamp.now().strftime('%Y-%m-%d'),
    'base_currency': 'USD',
    'currency': cur,
    'rate': rates.get(cur),
    'fetched_at': pd.Timestamp.now()
} for cur in currencies])

# Load
df.to_sql('exchange_rates', engine, schema='raw', if_exists='append', index=False)
print(f"✓ Loaded {len(df)} rows to raw.exchange_rates")