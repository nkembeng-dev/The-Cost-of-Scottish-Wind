"""Fetch one day of half-hourly GB generation by fuel type from Elexon (FUELHH).

Usage:
    python src/fetch_elexon.py              # defaults to yesterday
    python src/fetch_elexon.py 2026-12-01   # a specific settlement date

Saves the raw data to data/raw/fuelhh_<date>.csv and prints a quick
summary of wind output.

Contains BMRS data (c) Elexon Limited copyright and database right.
"""

import sys
from datetime import date, datetime, timedelta
from pathlib import Path

import pandas as pd
import requests

BASE_URL = "https://data.elexon.co.uk/bmrs/api/v1"
RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"


def fetch_fuelhh(settlement_date: str) -> pd.DataFrame:
    """Return half-hourly generation by fuel type for one settlement date."""
    url = f"{BASE_URL}/datasets/FUELHH"
    params = {
        "settlementDateFrom": settlement_date,
        "settlementDateTo": settlement_date,
        "format": "json",
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()  # stops with a clear error if the request failed

    payload = response.json()
    # Some Elexon endpoints wrap results in {"data": [...]}, others return a list.
    records = payload["data"] if isinstance(payload, dict) else payload
    return pd.DataFrame(records)


def summarise_wind(df: pd.DataFrame) -> None:
    """Print the fuel types found and a short summary of wind output."""
    print(f"\nColumns: {list(df.columns)}")
    if "fuelType" not in df.columns or "generation" not in df.columns:
        print("Unexpected columns: check the printed list above against the API docs.")
        return

    print(f"Fuel types: {sorted(df['fuelType'].unique())}")

    wind = df[df["fuelType"].str.upper() == "WIND"]
    if wind.empty:
        print("No rows with fuelType == 'WIND'. Check the fuel types printed above.")
        return

    print(f"\nWind output (MW) across {len(wind)} settlement periods:")
    print(f"  average: {wind['generation'].mean():,.0f}")
    print(f"  peak:    {wind['generation'].max():,.0f}")
    print(f"  lowest:  {wind['generation'].min():,.0f}")


def main() -> None:
    if len(sys.argv) > 1:
        settlement_date = sys.argv[1]
        datetime.strptime(settlement_date, "%Y-%m-%d")  # error if format is wrong
    else:
        settlement_date = (date.today() - timedelta(days=1)).isoformat()

    print(f"Fetching FUELHH for {settlement_date} ...")
    df = fetch_fuelhh(settlement_date)
    print(f"Got {len(df)} rows.")

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    out_path = RAW_DIR / f"fuelhh_{settlement_date}.csv"
    df.to_csv(out_path, index=False)
    print(f"Saved to {out_path}")

    summarise_wind(df)


if __name__ == "__main__":
    main()
