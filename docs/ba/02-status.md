# Status: project closed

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
| 1.5 D | Sources DS-01 to DS-05 registered | `docs/ba/airtable/Data Sources.csv` |
| 1.6 | Exit checklist done, repo clean and pushed | `docs/ba/airtable/BUILD-STEPS.md` |
| Extra | Simulated base: 12,000 accounts, 168,625 account-months | `src/simulate_subscribers.py` |
| Extra | Data Dictionary: 35 real columns | `docs/ba/airtable/Data Dictionary.csv` |
| Extra | Dashboard: spike ratio 4.50, ARPU 156.79 | `docs/images/promo-churn-dashboard.png` |
| Extra | Public page with live Power BI embed (BR-06) | https://ameypsawant.github.io/promo-churn-analysis/ |

## The four plans

| Plan | Down/Up Mbps | Promo | Months | After promo | Jump |
|---|---|---|---|---|---:|
| Fiber 500 Internet | 504 / 511 | 104.99 | 2 | 149.99 | +45.00 (+42.9%) |
| Fiber 1 Gig Internet | 927 / 954 | 119.99 | 2 | 184.99 | +65.00 (+54.2%) |
| Fiber 2 Gig Internet | 2342 / 2376 | 154.99 | 2 | 234.99 | +80.00 (+51.6%) |
| Fiber 5 Gig Internet | 5007 / 503 | 164.99 | 2 | 269.99 | +105.00 (+63.6%) |

## Dashboard result

| Measure | All segments | Promo only | No promo |
|---|---|---|---|
| Hazard at tenure 1–12 | about 0.75% | about 0.70% | about 0.82% |
| Hazard at tenure 13 | 3.37% | 4.50% | 0.72% |
| Spike ratio | 4.50 | 6.30 | 0.87 |
| ARPU | 156.79 | 142.02 | - |

The base is simulated. The effect is planted (assumption A-01). The page shows the method, not the market.

## Tests

Nine test cases, all pass: TC-01 to TC-09. See `docs/ba/airtable/Test Cases.csv`. The checks cover duplicates, the fact-to-dimension balance, the flag values, one churn per account, the plans file, the promo spike, the no-promo control, the script-to-dashboard match, and the chart.

## Defects

| Id | Defect | Severity | Status |
|---|---|---|---|
| DEF-01 | Frontier swaps `monthly_price` and `intro_rate_price` | High | Open |
| DEF-02 | Frontier speeds are in kbps, not Mbps | Medium | Open |
| DEF-03 | Fiber 5 Gig upload shows 503 Mbps, likely a source error | Low | Open |

These are source defects. The project keeps the printed values and records the reading rule in the Data Dictionary.

## Findings from the source data

1. **Frontier swaps two price fields.** `monthly_price` holds the promo price and `intro_rate_price` holds the price after the promo. The FCC spec says the opposite.
2. **Speeds are in kbps in that file**, not Mbps. The values must be divided by 1000.
3. **The same plan has a different price in each market.** The common price was used for each plan. One row is one market, so the four rows may come from four markets.
4. **A 12-month promo adds only $5.00** (1 Gig 119.99 to 124.99). A 2-month promo adds $45 to $105. The ladder uses 2 months, because the 500 Mbps plan exists only with a 2-month promo.
5. **Fiber 5 Gig upload shows 503 Mbps.** 5 Gig is usually about 5000. This looks like a typing error in the source. The value is kept as printed.

## Requirements — all closed

| Id | Priority | State |
|---|---|---|
| BR-01 | Must | Done — hazard by tenure month on an at-risk basis |
| BR-02 | Must | Done — spike at month 13 vs no-promo control |
| BR-03 | Must | Done — 6-month churn after downgrade vs upgrade, full follow-up only |
| BR-04 | Should | Done — save-offer flag at tenure month 11 |
| BR-05 | Must | Done — script-to-dashboard match, 4.50 and 156.79 |
| BR-06 | Should | Done — public page, public repo, README complete |

## Risk note

The BRD assumes a 12-month promo. The real data shows that a 12-month promo is a small price shock and a 2-month promo is a large one. Keep both cases in the churn model and say this in the BRD.
