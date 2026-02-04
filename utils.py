import pandas as pd
import streamlit as st
import io

@st.cache_data
def load_data(file):
    """
    Loads data from CSV or Excel file.
    """
    try:
        if file.name.endswith('.csv'):
            return pd.read_csv(file)
        elif file.name.endswith('.xlsx'):
            return pd.read_excel(file)
        else:
            return None
    except Exception as e:
        st.error(f"Error loading file: {e}")
        return None

def clean_text(text):
    """
    Basic text cleaning helper.
    """
    if not isinstance(text, str):
        return ""
    return text.strip()

def format_score(score):
    """
    Formats a score (0.0 - 1.0) as a percentage string.
    """
    return f"{score * 100:.1f}%"
