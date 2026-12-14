# Promo Churn Analysis

Does churn rise when a promotional price ends? This project answers that
question with public broadband data, a simulated subscriber base, and a
Power BI dashboard.

## Status

Steps 1.1 to 1.6 are complete. The dashboard page is built. Tests and the
public site are open.

## The finding

Churn hazard is flat near 0.7 percent per month for tenure months 1 to 12.
In tenure month 13, when the first full-price bill arrives, it rises to
3.4 percent. The spike ratio is 4.50.

![Dashboard](docs/images/promo-churn-dashboard.png)

The base is simulated, so the effect is planted (assumption A-01). The
project shows the method, not the market.

## Data

| Source | What it holds | Where |
|---|---|---|
| FCC fixed broadband summary | Availability by county, as of 2026-06-30 | `data/raw/fcc/` |
| Census ACS 5-year, 2023 | Median income and households by county | `data/raw/census_acs5_county.csv` |
| Frontier broadband labels | Real promo and rack prices, 1,014 labels | `data/raw/labels/` |
| Simulated subscribers | 12,000 accounts, 168,625 account-months | `data/processed/` |

The two FCC files are large, so they stay out of git. `data/raw/README.md`
gives the download path and the filter to rebuild the county extracts.

## Rebuild

    python src/fetch_census.py          # needs CENSUS_API_KEY in .env
    python src/simulate_subscribers.py  # writes the three model tables

Dashboards: `docs/ba/03-powerbi-build.md` holds the load steps and the DAX
measures.

## Documents

- `docs/ba/00-project-charter.md`
- `docs/ba/01-BRD.md`
- `docs/ba/02-status.md`
- `docs/ba/03-powerbi-build.md`
- `docs/ba/airtable/` - the BA artifacts, as imported into Airtable