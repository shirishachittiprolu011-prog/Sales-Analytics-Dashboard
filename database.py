import pandas as pd
import streamlit as st

@st.cache_data
def get_sales_data():
    """Loads and formats sales records from the project data folder."""
    try:
        df = pd.read_csv("data/sales_data.csv")
        df["Date"] = pd.to_datetime(df["Date"])
        return df
    except FileNotFoundError:
        return None