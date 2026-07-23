import os
from sqlalchemy import create_engine
import streamlit as st

def get_engine():
    supabase_url = st.secrets.get("SUPABASE_URL") or os.getenv("SUPABASE_URL")
    
    if supabase_url:
        return create_engine(supabase_url)
    
    # Local fallback
    db_password = os.getenv("DB_PASSWORD")
    return create_engine(
        f"postgresql://postgres:{db_password}@localhost:5432/pakistan_economics"
    )