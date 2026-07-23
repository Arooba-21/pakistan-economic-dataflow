import requests
from bs4 import BeautifulSoup
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
import os

load_dotenv()

db_password = os.getenv("DB_PASSWORD")
engine = create_engine(f"postgresql://postgres:{db_password}@host.docker.internal:5432/pakistan_economics")

# 1. Setup Request
url = "https://psopk.com/en/fuels/fuel-prices"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")
    
    # 2. Extract the Effective Date
    effective_date_el = soup.find('a', class_='uk-accordion-title')

    if effective_date_el:
        raw_date_text = effective_date_el.text.strip()
        # Clean "Effective From: 2026-07-01" down to just "2026-07-01"
        effective_date = raw_date_text.replace('Effective From:', '').strip()
    else:
        # Fallback in case class name changes on the website
        effective_date = "Unknown"
        print("Warning: Could not find 'uk-accordion-header' element. Set effective_date to 'Unknown'.")

    # 3. Locate the primary Fuel Prices table
    target_table = soup.find("table") 
    
    if target_table:
        # Search ONLY inside target_table, NOT the global 'soup'
        rows = target_table.find_all("tr")
        fuel_data = []
        
        print(f"--- Processing Fuel Prices (Effective: {effective_date}) ---")
        for row in rows:
            cols = row.find_all('td')
            
            # Ensure the row has exactly name and price columns
            if len(cols) == 2:
                product = cols[0].text.strip()
                price_text = cols[1].text.strip()
                
                # Data Cleaning: Convert "Rs.310.71/Ltr" into float 310.71
                try:
                    clean_price = price_text.replace('Rs.', '').replace('/Ltr', '').strip()
                    price_float = float(clean_price)
                except ValueError:
                    # Skips table headers like "Product Name" / "Rs./Litre" which can't turn into floats
                    continue
                
                # Append clean, structured record
                fuel_data.append({
                    'date': pd.Timestamp.now().strftime('%Y-%m-%d'),
                    'effective_date': effective_date,
                    'product_name': product,
                    'price_pkr_per_litre': price_float,
                    'source': 'PSO',
                    'fetched_at': pd.Timestamp.now()
                })
        
        # 4. Load into Pandas DataFrame
        if fuel_data:
            df_fuel = pd.DataFrame(fuel_data)
            print("\nParsed DataFrame Preview:")
            print(df_fuel)
            
            df_fuel.to_sql('fuel_prices', engine, schema='raw', if_exists='append', index=False)
            print(f"Loaded {len(df_fuel)} fuel price rows")
        else:
            print("No valid fuel data parsed from the table.")
            
    else:
        print("Failed to locate the main fuel prices table.")
else:
    print(f"Failed to reach webpage. Status code: {response.status_code}")


