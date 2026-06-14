import streamlit as st

from database.db import fetch_all


@st.cache_data(ttl=300)
def get_dashboard_metrics():

    query = """
    SELECT

    COUNT(*) total,

    AVG(price) avg_price,

    AVG(mileage) avg_mileage,

    MAX(year) newest

    FROM cars
    """

    return fetch_all(query)