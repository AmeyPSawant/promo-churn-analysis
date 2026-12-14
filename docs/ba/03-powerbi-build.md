# Power BI build sheet

Goal: one page that shows the churn spike at promo expiry. Keep it to six visuals.

## 1. Make the data

```powershell
python src/simulate_subscribers.py
```

Writes `data/processed/fact_snapshot.csv` (168,625 rows), `dim_account.csv` (12,000 rows) and `fact_change.csv` (1,773 rows).

## 2. Load

1. Power BI Desktop > **Get data** > **Text/CSV**. Load all three files.
2. In **Model view**, drag `dim_account[account_id]` onto `fact_snapshot[account_id]` and onto `fact_change[account_id]`. Both are one-to-many.
3. Select `month` and `change_month`. **Data type** > **Date** > **Using locale** > `YYYY-MM`.
4. Set `price_paid`, `rack_rate`, `discount`, `price_delta` to **Decimal number**.

## 3. Measures

```dax
Churn Events = SUM ( fact_snapshot[churned_flag] )

At Risk = COUNTROWS ( fact_snapshot )

Hazard = DIVIDE ( [Churn Events], [At Risk] )

Steady Hazard =
CALCULATE (
    [Hazard],
    fact_snapshot[tenure_month] >= 4,
    NOT fact_snapshot[tenure_month] IN { 12, 13, 14, 15 }
)

Spike Ratio = DIVIDE ( CALCULATE ( [Hazard], fact_snapshot[tenure_month] = 13 ), [Steady Hazard] )

ARPU = AVERAGE ( fact_snapshot[price_paid] )

Net Adds =
CALCULATE ( [At Risk], fact_snapshot[tenure_month] = 1 ) - [Churn Events]
```

Put them in a table called `_Measures`.

## 4. Page: "Churn at promo end"

| Visual | Fields |
|---|---|
| Slicer | `fact_snapshot[promo_segment]` |
| Card | `[Spike Ratio]` |
| Card | `[ARPU]` |
| Line chart | Axis `tenure_month`, value `[Hazard]`. The spike sits at 13 |
| Column chart | Axis `month`, values `[Net Adds]` and `[Churn Events]` |
| Bar chart | Axis `plan`, value `[Churn Events]` |

Set the slicer to `Promo` for the screenshots. Take one screenshot with `No promo` to show the spike is absent.

## 5. Limits of the build

- The page measures a simulated base, not the market (A-01). Say so on the page, in a text box.
- `.pbix` stays out of git. Publish it as a GitHub Release asset and put a screenshot in the README.
