import requests
import csv
from bs4 import BeautifulSoup

url = "https://coinmarketcap.com/"
headers = {
    "User-Agent": "Mozilla/5.0"  # simple ASCII User-Agent
}

response = requests.get(url, headers=headers)
response.raise_for_status()

soup = BeautifulSoup(response.text, "lxml")

data = []
rows = soup.select("tbody tr")[:10]

for row in rows:
    try:
        rank = row.select_one("td:nth-child(1)").text.strip()
        name = row.select_one("td:nth-child(3) a.cmc-link").text.strip()
        symbol = row.select_one("td:nth-child(3) p").text.strip()
        price = row.select_one("td:nth-child(4) a").text.strip()
        market_cap = row.select_one("td:nth-child(7) p").text.strip()
        volume_24h = row.select_one("td:nth-child(8) a").text.strip()
        circulating_supply = row.select_one("td:nth-child(9) p").text.strip()

        data.append({
            "Rank": rank,
            "Name": name,
            "Symbol": symbol,
            "Price": price,
            "Market Cap": market_cap,
            "Volume 24h": volume_24h,
            "Circulating Supply": circulating_supply
        })
    except Exception as e:
        print("Skipping a row due to error:", e)

csv_file = "top10_coins.csv"
with open(csv_file, mode="w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=data[0].keys())
    writer.writeheader()
    writer.writerows(data)

print(f"CSV file '{csv_file}' created successfully!")
