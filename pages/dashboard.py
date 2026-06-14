import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))

import streamlit as st
import pandas as pd
from st_aggrid import AgGrid
from st_aggrid.grid_options_builder import GridOptionsBuilder

from database.db import fetch_all
from filters.query_builder import build_query
from filters.filter_values import get_unique_values
from utils.export_excel import convert_to_excel

st.set_page_config(
    page_title="Spinny Dashboard",
    layout="wide"
)

st.title("🚗 Spinny Dashboard")


########################################################
# Caching
########################################################

@st.cache_data
def load_filter_values():

    return {

        "brands": get_unique_values("make"),

        "models": get_unique_values("model"),

        "variants": get_unique_values("variant"),

        "fuel_types": get_unique_values("fuel_type"),

        "transmissions": get_unique_values("transmission"),

        "cities": get_unique_values("city"),

        "body_types": get_unique_values("body_type"),

        "colors": get_unique_values("color"),

        "seller_types": get_unique_values("seller_type")

    }


@st.cache_data
def load_dataframe(query, params):

    return fetch_all(query, params)


filter_values = load_filter_values()

########################################################
# Sidebar
########################################################

st.sidebar.header("Filters")

brand = st.sidebar.selectbox(
    "Brand",
    filter_values["brands"]
)

from filters.dependent_filters import (
    get_models,
    get_variants
)

models = get_models(brand)

model = st.sidebar.selectbox(
    "Model",
    models
)

variant = st.sidebar.selectbox(
    "Variant",
    filter_values["variants"]
)

fuel_type = st.sidebar.selectbox(
    "Fuel Type",
    filter_values["fuel_types"]
)

transmission = st.sidebar.selectbox(
    "Transmission",
    filter_values["transmissions"]
)

owners = st.sidebar.selectbox(
    "Owners",
    ["All", 1, 2, 3, 4]
)

city = st.sidebar.selectbox(
    "City",
    filter_values["cities"]
)

body_type = st.sidebar.selectbox(
    "Body Type",
    filter_values["body_types"]
)

color = st.sidebar.selectbox(
    "Color",
    filter_values["colors"]
)

seller_type = st.sidebar.selectbox(
    "Seller Type",
    filter_values["seller_types"]
)

assured_plus = st.sidebar.checkbox(
    "Assured Plus"
)

max_certified = st.sidebar.checkbox(
    "Max Certified"
)

price_range = st.sidebar.slider(
    "Price",
    100000,
    5000000,
    (100000, 5000000)
)

mileage_range = st.sidebar.slider(
    "Mileage",
    0,
    300000,
    (0, 300000)
)

year_range = st.sidebar.slider(
    "Year",
    2005,
    2026,
    (2005, 2026)
)

sort_by = st.sidebar.selectbox(
    "Sort By",
    [
        "Latest Listings",
        "Price Low to High",
        "Price High to Low",
        "Mileage Low to High",
        "Mileage High to Low",
        "Newest First",
        "Oldest First"
    ]
)

########################################################
# Filters Dictionary
########################################################

filters = {

    "make": brand,

    "model": model,

    "variant": variant,

    "fuel_type": fuel_type,

    "transmission": transmission,

    "owners": owners,

    "city": city,

    "body_type": body_type,

    "color": color,

    "seller_type": seller_type,

    "assured_plus": assured_plus,

    "max_certified": max_certified,

    "min_price": price_range[0],

    "max_price": price_range[1],

    "min_mileage": mileage_range[0],

    "max_mileage": mileage_range[1],

    "min_year": year_range[0],

    "max_year": year_range[1],

    "sort_by": sort_by

}

########################################################
# SQL Query
########################################################

query, params = build_query(filters)

df = load_dataframe(query, params)

########################################################
# KPIs
########################################################

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "Cars",
        len(df)
    )

with c2:

    if len(df):
        st.metric(
            "Average Price",
            f"₹{int(df['price'].mean()):,}"
        )

with c3:

    if len(df):
        st.metric(
            "Average Mileage",
            f"{int(df['mileage'].mean()):,}"
        )

with c4:

    if len(df):
        st.metric(
            "Newest Year",
            int(df["year"].max())
        )

########################################################
# Search
########################################################

search = st.text_input(
    "Search"
)

if search:

    search = search.lower()

    df = df[
        df["make"].str.lower().str.contains(search, na=False)
        |
        df["model"].str.lower().str.contains(search, na=False)
        |
        df["variant"].str.lower().str.contains(search, na=False)
    ]

########################################################
# Display Columns
########################################################

display_df = df[

    [

        "id",

        "make",

        "model",

        "variant",

        "year",

        "mileage",

        "fuel_type",

        "transmission",

        "owners",

        "city",

        "price"

    ]

]

########################################################
# AgGrid
########################################################

gb = GridOptionsBuilder.from_dataframe(display_df)

gb.configure_pagination(
    enabled=True,
    paginationPageSize=25
)

gb.configure_default_column(
    filter=True,
    sortable=True,
    resizable=True
)

gb.configure_selection(
    selection_mode="single",
    use_checkbox=True
)

grid_options = gb.build()

grid_response = AgGrid(

    display_df,

    gridOptions=grid_options,

    height=700,

    fit_columns_on_grid_load=True

)

########################################################
# Selected Row
########################################################

selected_rows = (grid_response.get("selected_rows") if isinstance(grid_response, dict) else None) or []

from components.car_popup import show_car_popup

if selected_rows:
    selected = selected_rows[0]
    # handle either dict row or other structure
    selected_id = selected.get("id") if isinstance(selected, dict) else selected[0] if isinstance(selected, (list, tuple)) else selected
    show_car_popup(selected_id)

    st.info(
        "Batch 4B will open a popup with complete car details."
    )


st.divider()

st.subheader("Export")

excel_file = convert_to_excel(df)

st.download_button(
    label="📥 Download Filtered Cars",
    data=excel_file,
    file_name="spinny_filtered_cars.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)