import json   # stores data in JSON format
import os     # file/folder handling
import requests  # API communication
from datetime import datetime  # for dynamic filenames

# -------------------------------
# API setup
# -------------------------------
url = "https://world.openfoodfacts.org/cgi/search.pl"

params = {
    "search_terms": "chocolate",   # fetch chocolate products
    "search_simple": 1,            # simple search (less strict)
    "page_size": 100,              # number of records
    "action": "process",           # trigger processing
    "json": 1                      # return JSON format
}
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

# -------------------------------
# Fetch data
# -------------------------------
try:
    print("Started fetching API...")

    response = requests.get(url, params=params, timeout=10,headers=headers)
    response.raise_for_status()

    data = response.json()

    print("Data fetched successfully!")

except requests.exceptions.RequestException as e:
    print(f"Error while fetching data: {e}")
    exit()

except json.JSONDecodeError as e:
    print(f"Invalid JSON response: {e}")
    exit()


# -------------------------------
# Create folder
# -------------------------------
folder = "data"

try:
    if not os.path.exists(folder):
        os.makedirs(folder)
        print("Created 'data' folder")
    else:
        print("Folder already exists")

except OSError as e:
    print(f"Error creating folder: {e}")
    exit()


# -------------------------------
# Create filename
# -------------------------------
date_str = datetime.now().strftime("%Y%m%d_%H%M%S")
file_path = os.path.join(folder, f"data_{date_str}.json")


# -------------------------------
# Save JSON file
# -------------------------------
try:
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    print(f"Data saved successfully to {file_path}")

except IOError as e:
    print(f"Error saving file: {e}")
    exit()