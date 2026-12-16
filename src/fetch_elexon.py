import sys
import pandas as pd
import requests

URL = "https://data.elexon.co.uk/bmrs/api/v1/datasets/FUELHH"


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python src/fetch_elexon.py YYYY-MM-DD")
        sys.exit(1)

    target_date = sys.argv[1]
    params = {
        "settlementDateFrom": target_date,
        "settlementDateTo": target_date,
        "format": "json",
    }

    response = requests.get(URL, params=params, timeout=30)
    response.raise_for_status()
    payload = response.json()

    rows = payload.get("data", payload)
    df = pd.DataFrame(rows)

    print("Rows returned:", len(df))
    print("Columns:", list(df.columns))
    if "fuelType" in df.columns:
        print("Fuel types:", sorted(df["fuelType"].dropna().unique().tolist()))


if __name__ == "__main__":
    main()
