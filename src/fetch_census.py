"""Download ACS 5-year county data for the Promo Churn project.

Writes data/raw/census_acs5_county.csv with one row per US county:
county_fips, name, state_fips, county_code, median_income, households.

Run from the repo root:
    python src/fetch_census.py

The key is read from the environment variable CENSUS_API_KEY.
If that is empty, the script reads it from a .env file in the repo root.
Free key: https://api.census.gov/data/key_signup.html
Set the vintage with ACS_VINTAGE (default 2023).
"""

import csv
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

VARIABLES = ["NAME", "B19013_001E", "B11001_001E"]
COLUMNS = [
    "county_fips",
    "name",
    "state_fips",
    "county_code",
    "median_income",
    "households",
]
OUT_PATH = Path("data") / "raw" / "census_acs5_county.csv"
DEFAULT_VINTAGE = "2023"


def load_key() -> str:
    key = os.environ.get("CENSUS_API_KEY", "").strip()
    if key:
        return key
    env_file = Path(".env")
    if env_file.exists():
        for raw_line in env_file.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if line.startswith("#") or "=" not in line:
                continue
            name, value = line.split("=", 1)
            if name.strip() == "CENSUS_API_KEY":
                return value.strip().strip('"').strip("'")
    sys.exit(
        "No Census key found. Set CENSUS_API_KEY in the environment, "
        "or put CENSUS_API_KEY=your-key in a .env file in the repo root."
    )


def build_url(vintage: str, key: str) -> str:
    base = "https://api.census.gov/data/{}/acs/acs5".format(vintage)
    params = {"get": ",".join(VARIABLES), "for": "county:*", "key": key}
    return "{}?{}".format(base, urllib.parse.urlencode(params))


def public_url(vintage: str) -> str:
    """The endpoint without the key. Safe to put in a document."""
    base = "https://api.census.gov/data/{}/acs/acs5".format(vintage)
    params = {"get": ",".join(VARIABLES), "for": "county:*"}
    return "{}?{}".format(base, urllib.parse.urlencode(params))


def fetch(url: str) -> list:
    try:
        with urllib.request.urlopen(url, timeout=120) as response:
            body = response.read().decode("utf-8")
    except urllib.error.HTTPError as error:
        sys.exit(
            "Census returned HTTP {}. Check the key and the vintage.\n{}".format(
                error.code, error.reason
            )
        )
    except urllib.error.URLError as error:
        sys.exit("Cannot reach the Census API: {}".format(error.reason))
    return json.loads(body)


def main() -> None:
    vintage = os.environ.get("ACS_VINTAGE", DEFAULT_VINTAGE)
    key = load_key()
    url = build_url(vintage, key)

    rows = fetch(url)
    if not rows or len(rows) < 2:
        sys.exit("The Census API returned no data rows.")

    header, data = rows[0], rows[1:]
    try:
        columns = [header.index(name) for name in VARIABLES]
    except ValueError:
        sys.exit("Unexpected header from the API: {}".format(header))

    records = []
    for row in data:
        name = row[columns[0]]
        state_fips = row[header.index("state")]
        county_code = row[header.index("county")]
        records.append(
            {
                "county_fips": state_fips + county_code,
                "name": name,
                "state_fips": state_fips,
                "county_code": county_code,
                "median_income": row[columns[1]],
                "households": row[columns[2]],
            }
        )

    records.sort(key=lambda item: item["county_fips"])
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUT_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(records)

    short_fips = [r["county_fips"] for r in records if len(r["county_fips"]) != 5]
    negatives = 0
    for record in records:
        try:
            if float(record["median_income"]) < 0:
                negatives += 1
        except ValueError:
            negatives += 1

    print("Vintage: {}".format(vintage))
    print("Endpoint: {}".format(public_url(vintage)))
    print("Wrote {} rows to {}".format(len(records), OUT_PATH))
    print("Rows with a county_fips that is not 5 characters: {}".format(len(short_fips)))
    print(
        "Rows with a negative or missing median_income: {} "
        "(Census error codes, not real income)".format(negatives)
    )


if __name__ == "__main__":
    main()
