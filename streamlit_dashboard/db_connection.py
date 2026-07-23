from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

load_dotenv()

def get_engine():
    if os.getenv("ENV") == "local":
        db_password = os.getenv("DB_PASSWORD")
 
    engine = create_engine(
        f"postgresql://postgres:{db_password}@localhost:5432/pakistan_economics"
    )
    return engine