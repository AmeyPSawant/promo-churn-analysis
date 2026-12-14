# Raw data

These files are downloaded, not versioned. The cleaned extracts next to them are in git.

## FCC Broadband Data Collection, as of 2026-06-30

1. Open https://broadbandmap.fcc.gov/data-download.
2. Keep the **By State** tab. Set **Availability Data As Of** to **Jun 30, 2026**.
3. In the **Summary** panel, download **Fixed Broadband Summary by Geography Type - Other Geographies** and **Provider Summary by Geography Type**.
4. Unzip into `data/raw/fcc/` and rename to `fcc_fixed_summary_2026-06-30.csv` and `fcc_provider_summary_2026-06-30.csv`.
5. Filter to the county rows (see `docs/ba/airtable/BUILD-STEPS.md`, Step 1.5, B.2). Outputs: `fixed_county_2026-06-30.csv` and `provider_county_2026-06-30.csv`.

Column definitions: `docs/bdc-data-downloads-output.pdf`.

## Census ACS 5-year

Run `python src/fetch_census.py`. It writes `data/raw/census_acs5_county.csv`. The API key stays in `.env`.