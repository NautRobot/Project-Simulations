import json
import pandas as pd
import dateutil

dataFrame = None

try:
    with open('device_config.json.json', 'r') as file:
        data = json.load(file)
        dataFrame = pd.DataFrame(data)
        dataFrame["last_update"] = dataFrame["last_update"].astype("timestamp[ms][pyarrow]")

except FileNotFoundError:
    print("Error: The file was not found.")
except json.JSONDecodeError as e:
    print(f"Error decoding JSON: {e}")

expiration_date = pd.to_datetime("2025-10-31")
dateSince = expiration_date - dataFrame["last_update"]

print(dataFrame)
print(dateSince)