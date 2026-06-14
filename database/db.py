import sqlite3
import pandas as pd
import streamlit as st

DB_PATH = "data/spinny.db"


@st.cache_resource
def get_connection():

    conn = sqlite3.connect(
        DB_PATH,
        check_same_thread=False
    )

    return conn


@st.cache_data(ttl=300)
def fetch_all(query, params=None):

    conn = get_connection()

    return pd.read_sql(
        query,
        conn,
        params=params
    )