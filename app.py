import streamlit as st
import sqlite3
import pandas as pd
import json

st.set_page_config(layout="wide")

conn = sqlite3.connect("spinny.db")

df = pd.read_sql("select * from cars", conn)

st.title("Spinny Dashboard")

###################
# Filters
###################

brand = st.selectbox(
    "Brand",
    ["All"] + sorted(df["make"].dropna().unique())
)

if brand != "All":
    df = df[df.make == brand]

fuel = st.selectbox(
    "Fuel",
    ["All"] + sorted(df["fuel_type"].dropna().unique())
)

if fuel != "All":
    df = df[df.fuel_type == fuel]

price_range = st.slider(
    "Price",
    int(df.price.min()),
    int(df.price.max()),
    (
        int(df.price.min()),
        int(df.price.max())
    )
)

df = df[
    (df.price >= price_range[0]) &
    (df.price <= price_range[1])
]

###################
# Cards
###################

for _, car in df.iterrows():

    with st.expander(
        f"{car.make} {car.model} {car.variant} - ₹{car.price:,}"
    ):

        c1, c2 = st.columns([1,2])

        with c1:

            if car.image_url:
                st.image(car.image_url)

        with c2:

            st.subheader(
                f"{car.make} {car.model}"
            )

            st.write("Year:", car.year)
            st.write("Mileage:", car.mileage)
            st.write("Fuel:", car.fuel_type)
            st.write("Transmission:", car.transmission)
            st.write("Owners:", car.owners)
            st.write("Body Type:", car.body_type)
            st.write("Color:", car.color)
            st.write("RTO:", car.rto)
            st.write("City:", car.city)
            st.write("Hub:", car.hub)

            st.write("EMI:", car.emi)

            st.write(
                "Insurance valid till:",
                f"{car.insurance_day}-{car.insurance_month}-{car.insurance_year}"
            )

            st.divider()

            st.subheader("Price Breakdown")

            st.write("Listing Price:", car.listing_price)
            st.write("Base Price:", car.base_price)
            st.write("Service Cost:", car.service_cost)
            st.write("RC Transfer:", car.rc_transfer_cost)
            st.write("Warranty:", car.warranty_cost)

            st.divider()

            st.subheader("Perks")

            try:
                perks = json.loads(car.perks)

                for p in perks:
                    st.success(p)

            except:
                pass