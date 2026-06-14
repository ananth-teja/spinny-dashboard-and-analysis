import requests
import sqlite3
import json
import time

BASE_URL = "https://api.spinny.com/v3/api/listing/v6/"

DB_PATH = "../data/spinny.db"

REQUEST_DELAY = 0.3

MAX_RETRIES = 3


def safe_get(d, *keys):
    """
    Safely navigate nested dictionaries.
    """

    value = d

    try:
        for key in keys:
            value = value[key]

        return value

    except:
        return None


conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()

page = 1

total_cars = 0

while True:

    params = {
        "product_type": "cars",
        "category": "used",
        "page": page
    }

    success = False

    for retry in range(MAX_RETRIES):

        try:

            response = requests.get(
                BASE_URL,
                params=params,
                timeout=30
            )

            response.raise_for_status()

            data = response.json()

            success = True

            break

        except Exception as e:

            print(f"Page {page} failed. Retry {retry + 1}")

            time.sleep(2)

    if not success:
        print("Skipping page:", page)
        page += 1
        continue

    cars = data.get("results", [])

    if len(cars) == 0:
        print("\nFinished.")
        break

    print(f"Page {page} -> {len(cars)} cars")

    for car in cars:

        #######################################
        # IMAGE
        #######################################

        image_url = ""

        try:
            image_url = (
                "https:"
                + car["images"][0]["file"]["moburl"]
            )

        except:
            pass

        #######################################
        # PERKS
        #######################################

        perks = []

        for p in car.get("perks_v2", []):

            heading = p.get("heading")

            if heading:
                perks.append(heading)

        perks_json = json.dumps(perks)

        #######################################
        # PRICE BREAKDOWN
        #######################################

        service_cost = 0
        rc_transfer_cost = 0
        warranty_cost = 0

        for addon in safe_get(car, "price_breakdown", "add_ons") or []:

            name = addon.get("name")

            if name == "servicing_cost":
                service_cost = addon.get("value", 0)

            elif name == "rc_transfer":
                rc_transfer_cost = addon.get("value", 0)

            elif name == "base_warranty_cost":
                warranty_cost = addon.get("value", 0)

        #######################################
        # INSERT
        #######################################

        cursor.execute("""
        INSERT OR REPLACE INTO cars
        VALUES (
        ?,?,?,?,?,?,?,?,?,?,
        ?,?,?,?,?,?,?,?,?,?,
        ?,?,?,?,?,?,?,?,?,?,
        ?,?,?,?,?,?,?,?,?,?,
        ?
        )
        """,
        (

            # id
            car.get("id"),

            # make model variant
            car.get("make"),
            car.get("model"),
            car.get("variant"),

            # prices
            car.get("price"),
            safe_get(car, "price_breakdown", "base_listing_price"),
            safe_get(car, "price_breakdown", "listing_price"),

            # years
            car.get("make_year"),
            car.get("registration_year"),

            # mileage
            car.get("mileage"),

            # fuel/transmission
            car.get("fuel_type"),
            car.get("transmission"),
            car.get("transmission_sub_type"),

            # owners
            car.get("no_of_owners"),

            # location
            car.get("city"),
            car.get("hub"),

            # body
            car.get("body_type"),
            car.get("color"),
            car.get("rto"),

            # seller
            car.get("seller_type"),

            # emi
            car.get("emi"),

            # insurance validity
            safe_get(car, "applicable_insurance_validity", "year"),
            safe_get(car, "applicable_insurance_validity", "month"),
            safe_get(car, "applicable_insurance_validity", "day"),

            # image
            image_url,

            # breakdown
            service_cost,
            rc_transfer_cost,
            warranty_cost,

            # discount
            safe_get(car, "discount", "value"),

            # perks
            perks_json,

            # publish date
            car.get("latest_publish_date"),

            # assured plus
            int(car.get("is_assured_plus", False)),

            # max certified
            int(car.get("is_max_certified", False)),

            # exchange bonus
            car.get("exchange_bonus"),

            # booked
            int(car.get("booked", False)),

            # home test drive
            int(car.get("home_test_drive_available", False)),

            # categories
            car.get("car_category"),
            car.get("procurement_category"),

            # shortlist count
            car.get("shortlist_count"),

            # status
            car.get("tag_status"),

            # created_on
            safe_get(
                car,
                "current_price_data",
                "created_on"
            )

        ))

        total_cars += 1

    conn.commit()

    page += 1

    time.sleep(REQUEST_DELAY)

conn.close()

print()

print("Total cars inserted:", total_cars)