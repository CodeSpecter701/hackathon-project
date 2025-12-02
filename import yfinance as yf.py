import yfinance as yf
import pandas as pd
import os
from datetime import datetime

# -----------------------------
# CONFIG — BUCKET NAME
# -----------------------------
bucket_name = "data-hackathon-smit-qaiser"

# Base path simulating S3 bucket locally
BASE_DIR = os.path.join(os.getcwd(), bucket_name)


def ensure_path(path):
    """Create local folders similar to S3 structure."""
    if not os.path.exists(path):
        os.makedirs(path)


def fetch_and_save_yfinance_csv(symbol="AAPL"):
    # 1) Current timestamp
    now = datetime.utcnow()
    
    year = now.strftime("%Y")
    month = now.strftime("%m")
    day = now.strftime("%d")
    hour_min = now.strftime("%H%M")

    # 2) Build path like S3
    output_dir = os.path.join(BASE_DIR, "raw", "yahoofinance", year, month, day)
    ensure_path(output_dir)

    # 3) Output file name
    file_path = os.path.join(output_dir, f"{hour_min}.csv")

    # 4) Pull yfinance data
    ticker = yf.Ticker(symbol)
    data = ticker.history(period="1d", interval="1m").tail(1)

    # 5) Add metadata columns
    data = data.reset_index()
    data["timestamp"] = now.isoformat()
    data["source"] = "yahoofinance"
    data["symbol"] = symbol
    data["status"] = "success"

    # 6) Save CSV locally
    data.to_csv(file_path, index=False)

    print(f"✔ CSV saved at: {file_path}")


if __name__ == "__main__":
    # Fetch and save CSV for multiple symbols if needed
    symbols = ["AAPL", "MSFT", "GOOG"]
    for sym in symbols:
        fetch_and_save_yfinance_csv(sym)
