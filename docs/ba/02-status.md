# Status: end of Step 1.5

Date: 2026-12-14

## Done

| Step | Result | Where |
|---|---|---|
| 1.1–1.2 | Airtable base `Promo Churn - BA Workbench` built | Airtable |
| 1.3 | Charter, 7 sections | `docs/ba/00-project-charter.md` |
| 1.4 | BRD, 9 sections, 11 metric definitions | `docs/ba/01-BRD.md` |
| 1.5 A | Census ACS 5-year fetch script | `src/fetch_census.py` |
| 1.5 B | FCC county extracts: 3,232 fixed rows, 45,366 provider rows | `data/raw/fcc/` |
| 1.5 C | Four Frontier fiber plans with promo price, months and after-promo price | `data/raw/plans_raw.csv` |
| 1.5 C | Frontier label file, 1,014 rows | `data/raw/labels/` |
| 1.5 D | Sources DS-01 to DS-04 registered | `docs/ba/airtable/Data Sources.csv` |

## The four plans

| Plan | Down/Up Mbps | Promo | Months | After promo | Jump |
|---|---|---|---|---|---|
| Fiber 500 Internet | 504 / 511 | 104.99 | 2 | 149.99 | +45.00 (+42.9%) |
| Fiber 1 Gig Internet | 927 / 954 | 119.99 | 2 | 184.99 | +65.00 (+54.2%) |
| Fiber 2 Gig Internet | 2342 / 2376 | 154.99 | 2 | 234.99 | +80.00 (+51.6%) |
| Fiber 5 Gig Internet | 5007 / 503 | 164.99 | 2 | 269.99 | +105.00 (+63.6%) |

## Findings from the source data

1. **Frontier swaps two price fields.** `monthly_price` holds the promo price and `intro_rate_price` holds the price after the promo. The FCC spec says the opposite. This is a source defect, logged for the Data Dictionary.
2. **Speeds are in kbps in that file**, not Mbps. The values must be divided by 1000.
3. **The same plan has a different price in each market.** The common price was used for each plan. One row is one market, so the four rows may come from four markets.
4. **A 12-month promo adds only $5.00** (1 Gig 119.99 to 124.99). A 2-month promo adds $45 to $105. The ladder uses 2 months, because the 500 Mbps plan exists only with a 2-month promo.
5. **Fiber 5 Gig upload shows 503 Mbps.** 5 Gig is usually about 5000. This looks like a typing error in the source. The value is kept as printed.

## Not done

- Step 1.6 exit checklist: the remaining items need a check in Airtable and in git.
- Part 2 and later: churn data model, simulated subscriber base, analysis, report, and the Data Dictionary and Test Case rewrites.
- DS-05 (simulated subscriber base) has no script yet.

## Risk

The project plan assumes a 12-month promo. The real data shows that a 12-month promo is a small price shock and a 2-month promo is a large one. Say this in the BRD and keep both cases in the churn model.
