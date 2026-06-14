import sqlite3

conn = sqlite3.connect("../data/spinny.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS cars(

id INTEGER PRIMARY KEY,

make TEXT,
model TEXT,
variant TEXT,

price INTEGER,
base_price INTEGER,
listing_price INTEGER,

year INTEGER,
registration_year INTEGER,

mileage INTEGER,

fuel_type TEXT,
transmission TEXT,
transmission_sub_type TEXT,

owners INTEGER,

city TEXT,
hub TEXT,

body_type TEXT,
color TEXT,
rto TEXT,

seller_type TEXT,

emi INTEGER,

insurance_year INTEGER,
insurance_month INTEGER,
insurance_day INTEGER,

image_url TEXT,

service_cost INTEGER,
rc_transfer_cost INTEGER,
warranty_cost INTEGER,

discount INTEGER,

perks TEXT,

latest_publish_date TEXT,

is_assured_plus INTEGER,
is_max_certified INTEGER,

exchange_bonus INTEGER,

booked INTEGER,
home_test_drive_available INTEGER,

car_category TEXT,
procurement_category TEXT,

shortlist_count INTEGER,

tag_status TEXT,

created_on TEXT

)
""")

conn.commit()

conn.close()

print("Table created successfully.")