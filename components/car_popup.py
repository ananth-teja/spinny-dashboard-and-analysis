import streamlit as st
import json

from streamlit_modal import Modal

from database.db import fetch_all


def show_car_popup(car_id):

    query = """
    SELECT *
    FROM cars
    WHERE id=?
    """

    df = fetch_all(query, [car_id])

    if len(df) == 0:
        return

    car = df.iloc[0]

    modal = Modal(
        title=f"{car.make} {car.model} {car.variant}",
        key=f"car_{car_id}"
    )

    if st.button(
            f"View Details - {car.make} {car.model}",
            key=f"btn_{car_id}"
    ):
        modal.open()

    if modal.is_open():

        with modal.container():

            ####################################################
            # IMAGE + BASIC DETAILS
            ####################################################

            col1, col2 = st.columns([1, 2])

            with col1:

                if car.image_url:
                    st.image(
                        car.image_url,
                        use_container_width=True
                    )

            with col2:

                st.subheader(
                    f"{car.make} {car.model}"
                )

                st.write("Variant:", car.variant)

                st.write("Price:", f"₹{car.price:,}")

                st.write("Year:", car.year)

                st.write(
                    "Registration Year:",
                    car.registration_year
                )

                st.write(
                    "Mileage:",
                    f"{car.mileage:,} km"
                )

                st.write(
                    "Fuel Type:",
                    car.fuel_type
                )

                st.write(
                    "Transmission:",
                    car.transmission
                )

                st.write(
                    "Owners:",
                    car.owners
                )

                st.write(
                    "Body Type:",
                    car.body_type
                )

                st.write(
                    "Color:",
                    car.color
                )

                st.write(
                    "RTO:",
                    car.rto
                )

                st.write(
                    "Seller Type:",
                    car.seller_type
                )

                st.write(
                    "City:",
                    car.city
                )

                st.write(
                    "Hub:",
                    car.hub
                )

            st.divider()

            ####################################################
            # FINANCIALS
            ####################################################

            st.subheader("Financial Information")

            c1, c2, c3 = st.columns(3)

            with c1:

                st.metric(
                    "Price",
                    f"₹{car.price:,}"
                )

                st.metric(
                    "EMI",
                    f"₹{car.emi:,}"
                    if car.emi else "N/A"
                )

            with c2:

                st.metric(
                    "Warranty Cost",
                    f"₹{car.warranty_cost:,}"
                )

                st.metric(
                    "Service Cost",
                    f"₹{car.service_cost:,}"
                )

            with c3:

                st.metric(
                    "RC Transfer",
                    f"₹{car.rc_transfer_cost:,}"
                )

                st.metric(
                    "Discount",
                    f"₹{car.discount:,}"
                )

            st.divider()

            ####################################################
            # INSURANCE
            ####################################################

            st.subheader(
                "Insurance Validity"
            )

            insurance_date = (
                f"{car.insurance_day}-"
                f"{car.insurance_month}-"
                f"{car.insurance_year}"
            )

            st.success(insurance_date)

            st.divider()

            ####################################################
            # SPECIAL FEATURES
            ####################################################

            st.subheader(
                "Special Features"
            )

            c1, c2, c3 = st.columns(3)

            with c1:

                if car.is_assured_plus:
                    st.success(
                        "Assured Plus"
                    )

                else:
                    st.warning(
                        "No Assured Plus"
                    )

            with c2:

                if car.is_max_certified:
                    st.success(
                        "Max Certified"
                    )

                else:
                    st.warning(
                        "Not Max Certified"
                    )

            with c3:

                if car.home_test_drive_available:
                    st.success(
                        "Home Test Drive Available"
                    )

                else:
                    st.warning(
                        "No Home Test Drive"
                    )

            st.divider()

            ####################################################
            # EXCHANGE BONUS
            ####################################################

            st.subheader(
                "Exchange Bonus"
            )

            st.metric(
                "Bonus",
                f"₹{car.exchange_bonus:,}"
                if car.exchange_bonus
                else "0"
            )

            st.divider()

            ####################################################
            # PERKS
            ####################################################

            st.subheader(
                "Perks"
            )

            try:

                perks = json.loads(car.perks)

                if len(perks):

                    for perk in perks:

                        st.success(
                            perk
                        )

                else:

                    st.info(
                        "No perks available"
                    )

            except:

                st.info(
                    "No perks available"
                )

            st.divider()

            ####################################################
            # STATUS
            ####################################################

            st.subheader(
                "Status"
            )

            st.write(
                "Tag Status:",
                car.tag_status
            )

            st.write(
                "Car Category:",
                car.car_category
            )

            st.write(
                "Procurement Category:",
                car.procurement_category
            )

            st.write(
                "Shortlist Count:",
                car.shortlist_count
            )

            st.write(
                "Latest Publish Date:",
                car.latest_publish_date
            )