import sqlite3

conn = sqlite3.connect("../data/spinny.db")

cursor = conn.cursor()

indexes = [

"CREATE INDEX IF NOT EXISTS idx_make ON cars(make)",

"CREATE INDEX IF NOT EXISTS idx_model ON cars(model)",

"CREATE INDEX IF NOT EXISTS idx_variant ON cars(variant)",

"CREATE INDEX IF NOT EXISTS idx_price ON cars(price)",

"CREATE INDEX IF NOT EXISTS idx_year ON cars(year)",

"CREATE INDEX IF NOT EXISTS idx_city ON cars(city)",

"CREATE INDEX IF NOT EXISTS idx_body_type ON cars(body_type)",

"CREATE INDEX IF NOT EXISTS idx_fuel_type ON cars(fuel_type)",

"CREATE INDEX IF NOT EXISTS idx_transmission ON cars(transmission)",

"CREATE INDEX IF NOT EXISTS idx_owners ON cars(owners)",

"CREATE INDEX IF NOT EXISTS idx_mileage ON cars(mileage)",

"CREATE INDEX IF NOT EXISTS idx_color ON cars(color)",

"CREATE INDEX IF NOT EXISTS idx_tag_status ON cars(tag_status)"

]

for index_sql in indexes:
    cursor.execute(index_sql)

conn.commit()

conn.close()

print("Indexes created successfully.")