# Promo Churn Analysis

Does churn rise when a promotional price ends?

**Live page:** https://ameypsawant.github.io/promo-churn-analysis/

**Power BI dashboard:** [Open the live dashboard](https://app.powerbi.com/view?r=eyJrIjoiZWRmYWE4MDAtMjk4MC00NTZiLWI3MjAtM2QwNDFjZWIxM2NmIiwidCI6IjAzNWRkZWY2LTI0MzMtNDhiNi04NTI2LTcwY2E4MTgxZjc2ZCIsImMiOjN9)

**Airtable BA workbench:** [Open the shared view](https://airtable.com/app6ykW4ppi6673uP/shrZwRhZ07JPkXqM1)

## The finding

- Churn hazard is flat near 0.75% per month for tenure months 1 to 12.
- In tenure month 13, when the first full-price bill arrives, hazard rises to 3.37%.
- The spike ratio is 4.50.
- ARPU is 156.79.

The subscriber base is simulated. The effect is planted (assumption A-01). The project shows the method, not the market.

## Dashboard

GitHub Markdown does not run iframes. Use the Power BI link above, or see the live embed on the live page.

- Dashboard source: Power BI report `promo-churn`. The `.pbix` is attached to a GitHub Release.
- The embed link is public because the data is simulated. Never use Publish to web on a report with real customer data. The model is visible to anyone who opens the link.

## The four plans

Real plans, read from Frontier broadband labels on 2026-12-14. File: `data/raw/plans_raw.csv`.

| Plan | Down/Up Mbps | Promo | Months | After promo | Jump |
|---|---|---|---|---|---:|
| Fiber 500 Internet | 504 / 511 | 104.99 | 2 | 149.99 | +45.00 (+42.9%) |
| Fiber 1 Gig Internet | 927 / 954 | 119.99 | 2 | 184.99 | +65.00 (+54.2%) |
| Fiber 2 Gig Internet | 2342 / 2376 | 154.99 | 2 | 234.99 | +80.00 (+51.6%) |
| Fiber 5 Gig Internet | 5007 / 503 | 164.99 | 2 | 269.99 | +105.00 (+63.6%) |

## Method

1. Download FCC broadband summaries by county and the Census ACS 5-year file.
2. Read four Frontier fiber plans from the provider's broadband labels: promo price, promo months and price after the promo.
3. Simulate 12,000 accounts over 24 months. Hazard is 0.7% per month, rising to 4.5% at tenure month 13 for the promo group.
4. Compare the promo group with a no-promo control. The control ratio is 0.87, close to 1.
5. Measure hazard on an at-risk basis, not a blended rate.

Scripts: `src/fetch_census.py`, `src/simulate_subscribers.py`.

## Sources

| Source | What it holds |
|---|---|
| FCC fixed broadband summary | Availability by county, as of 2026-06-30 |
| Census ACS 5-year, 2023 | Median income and households by county |
| Frontier broadband labels | 1,014 labels with real promo and rack prices |
| Simulated subscribers | 12,000 accounts, 168,625 account-months |

## Limits

- The subscriber base is simulated. The effect is planted. The project shows the method, not the market.
- Frontier swaps two price fields in its label file and gives speeds in kbps. The project keeps the printed values and records the reading rule.
- The Fiber 5 Gig upload shows 503 Mbps. This looks like a typing error in the source.
- One row in the plans file is one market. The four plans may come from four markets.

## Documents

- [Charter](docs/ba/00-project-charter.md)
- [Business requirements](docs/ba/01-BRD.md)
- [Status](docs/ba/02-status.md)
- [Power BI build sheet](docs/ba/03-powerbi-build.md)
- [Airtable workbench](docs/ba/airtable/BUILD-STEPS.md)
- [Airtable shared view](https://airtable.com/app6ykW4ppi6673uP/shrZwRhZ07JPkXqM1)
- [Power BI dashboard](https://app.powerbi.com/view?r=eyJrIjoiZWRmYWE4MDAtMjk4MC00NTZiLWI3MjAtM2QwNDFjZWIxM2NmIiwidCI6IjAzNWRkZWY2LTI0MzMtNDhiNi04NTI2LTcwY2E4MTgxZjc2ZCIsImMiOjN9)

## Project state

- All Must requirements (BR-01, BR-02, BR-03, BR-05) are done.
- BR-04 (Should) is done: the save-offer timing is tenure month 11, so the offer lands before the month 13 bill.
- BR-06 (Should) is done: the live page, this repository and the complete README are public.
- Airtable is the BA tracker only. It holds requirements, stories, tests, defects and RAID items. It does not hold fact data.

Free tools only. Public data and simulated subscribers.