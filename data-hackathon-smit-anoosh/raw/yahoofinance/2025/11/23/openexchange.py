import csv
from datetime import datetime, timedelta
import os
import random

# Folder to save CSVs
output_folder = "dummy_openexchangerates_files"
os.makedirs(output_folder, exist_ok=True)

# Base currency
base_currency = "USD"

# List of sample currencies
currency_list = ["USD", "EUR", "GBP", "JPY", "AUD", "CAD", "CHF", "NZD", "CNY", "INR"]

# File path
file_path = os.path.join(output_folder, "openexchangerates_dummy.csv")

# Create CSV with 50 rows
with open(file_path, mode='w', newline='') as file:
    writer = csv.writer(file)
    # Header
    writer.writerow(["currency", "rate", "base_currency", "scrape_time", "source"])
    
    for i in range(50):
        currency = random.choice(currency_list)
        rate = round(random.uniform(0.5, 150), 4)  # Random rate between 0.5 and 150
        scrape_time = (datetime.now() - timedelta(minutes=random.randint(0, 60))).strftime("%m/%d/%Y %H:%M")
        source = "https://openexchangerates.org"
        writer.writerow([currency, rate, base_currency, scrape_time, source])

print(f"CSV with 50 rows saved at: {file_path}")
