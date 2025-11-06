import json
import mysql.connector
from pathlib import Path

# Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="admin123",
    database="data_engineer_assessment"
)
cursor = conn.cursor()

# Load JSON Data
import requests
url = "https://raw.githubusercontent.com/100x-Home-LLC/data_engineer_assessment/refs/heads/main/data/fake_property_data_new.json"
data = requests.get(url).json()

# Iterate over each propert
for row in data:
    
    property_vals = (
        row.get("property_id"),
        row.get("address"),
        row.get("city"),
        row.get("state"),
        row.get("zip")
    )
    cursor.execute("""
        INSERT INTO property (property_id, address, city, state, zip)
        VALUES (%s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE address=VALUES(address)
    """, property_vals)

    # Adding inserts for HOA, valuation, etc. using property_id as FK

conn.commit()
cursor.close()
conn.close()
