"""Make the simulated subscriber base for the Promo Churn project.

Writes three CSVs to data/processed/:
    fact_snapshot.csv  one row per active account per month
    dim_account.csv    one row per account
    fact_change.csv    one row per plan change

Run from the repo root:
    python src/simulate_subscribers.py

The data is simulated. The effects are planted (A-01). Do not read a result
as a fact about the market.
"""

import csv
import random
from pathlib import Path

SEED = 20261214
N_ACCOUNTS = 12000
FIRST_MONTH = (2024, 1)
HORIZON = 24          # months of history
JOIN_LAST = 18        # last month an account can join, so all have follow-up
PROMO_SHARE = 0.70
PROMO_MONTHS = 12     # A-02: first full-price bill is tenure month 13

# Real plan names and prices from data/raw/plans_raw.csv.
# Rack rate is the price after the promo.
PLANS = [
    ("Fiber 500 Internet", 104.99, 149.99, 504),
    ("Fiber 1 Gig Internet", 119.99, 184.99, 927),
    ("Fiber 2 Gig Internet", 154.99, 234.99, 2342),
    ("Fiber 5 Gig Internet", 164.99, 269.99, 5007),
]
PLAN_WEIGHT = [0.35, 0.35, 0.20, 0.10]

# Real FIPS codes, used as the community key (D-01).
COUNTIES = ["06037", "36061", "48201", "04013", "17031",
            "13121", "47157", "06065", "12086", "39035"]

OUT_DIR = Path("data") / "processed"


def month_label(index):
    """Month 0 is the first month of history. Returns YYYY-MM."""
    year, month = FIRST_MONTH
    total = year * 12 + (month - 1) + index
    return "{:04d}-{:02d}".format(total // 12, total % 12 + 1)


def hazard(tenure, promo_segment):
    """Monthly churn probability. The price step is planted at tenure 13."""
    if promo_segment == "Promo":
        if tenure == 13:
            return 0.045     # the first full-price bill
        if 14 <= tenure <= 15:
            return 0.010
        return 0.007
    return 0.008


def main():
    rng = random.Random(SEED)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    snapshot, accounts, changes = [], [], []
    for n in range(1, N_ACCOUNTS + 1):
        account_id = "A-{:06d}".format(n)
        start = rng.randrange(0, JOIN_LAST + 1)
        promo = "Promo" if rng.random() < PROMO_SHARE else "No promo"
        plan_index = rng.choices(range(len(PLANS)), weights=PLAN_WEIGHT)[0]
        county = rng.choice(COUNTIES)
        churned_flag, churn_month = 0, ""

        for month_index in range(start, HORIZON):
            tenure = month_index - start + 1
            plan_name, promo_price, rack_price, _ = PLANS[plan_index]

            if promo == "Promo" and tenure <= PROMO_MONTHS:
                paid = promo_price
            else:
                paid = rack_price

            # Plan change: one per account at most, from tenure 6.
            if tenure >= 6 and rng.random() < 0.02:
                if plan_index < len(PLANS) - 1 and rng.random() < 0.5:
                    new_index = plan_index + 1
                    kind = "Upgrade"
                elif plan_index > 0:
                    new_index = plan_index - 1
                    kind = "Downgrade"
                else:
                    new_index = plan_index
                    kind = "Downgrade"
                if new_index != plan_index:
                    new_name, new_promo, new_rack, _ = PLANS[new_index]
                    changes.append({
                        "change_id": "C-{:05d}".format(len(changes) + 1),
                        "account_id": account_id,
                        "change_month": month_label(month_index),
                        "change_type": kind,
                        "from_plan": plan_name,
                        "to_plan": new_name,
                        "price_delta": "{:.2f}".format(
                            (new_promo if promo == "Promo" and tenure <= PROMO_MONTHS else new_rack)
                            - paid),
                    })
                    plan_index = new_index
                    plan_name, promo_price, rack_price, _ = PLANS[plan_index]
                    paid = promo_price if (promo == "Promo" and tenure <= PROMO_MONTHS) else rack_price

            # Churn check. A churned account keeps this month as its last row.
            will_churn = rng.random() < hazard(tenure, promo)

            snapshot.append({
                "month": month_label(month_index),
                "account_id": account_id,
                "tenure_month": tenure,
                "plan": plan_name,
                "promo_segment": promo,
                "promo_months": PROMO_MONTHS if promo == "Promo" else 0,
                "price_paid": "{:.2f}".format(paid),
                "rack_rate": "{:.2f}".format(rack_price),
                "discount": "{:.2f}".format(rack_price - paid),
                "county_fips": county,
                "churned_flag": 1 if will_churn else 0,
            })

            if will_churn:
                churned_flag, churn_month = 1, month_label(month_index)
                break

        accounts.append({
            "account_id": account_id,
            "activation_month": month_label(start),
            "first_plan": PLANS[plan_index][0],
            "promo_segment": promo,
            "county_fips": county,
            "churn_month": churn_month,
            "churned": churned_flag,
            "last_month": snapshot[-1]["month"] if snapshot and snapshot[-1]["account_id"] == account_id else "",
        })

    write(snapshot, OUT_DIR / "fact_snapshot.csv",
          ["month", "account_id", "tenure_month", "plan", "promo_segment",
           "promo_months", "price_paid", "rack_rate", "discount",
           "county_fips", "churned_flag"])
    write(accounts, OUT_DIR / "dim_account.csv",
          ["account_id", "activation_month", "first_plan", "promo_segment",
           "county_fips", "churn_month", "churned", "last_month"])
    write(changes, OUT_DIR / "fact_change.csv",
          ["change_id", "account_id", "change_month", "change_type",
           "from_plan", "to_plan", "price_delta"])

    report(snapshot, accounts, changes)


def write(rows, path, columns):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)
    print("Wrote {:>7} rows to {}".format(len(rows), path))


def report(snapshot, accounts, changes):
    at_risk, events = {}, {}
    for row in snapshot:
        t = row["tenure_month"]
        at_risk[t] = at_risk.get(t, 0) + 1
        if row["churned_flag"] == 1:
            events[t] = events.get(t, 0) + 1

    print("\nAccounts: {}".format(len(accounts)))
    print("Account-months: {}".format(len(snapshot)))
    print("Plan changes: {}".format(len(changes)))
    print("Churn events: {}".format(sum(events.values())))

    print("\nHazard by tenure month (all segments):")
    for t in sorted(at_risk):
        h = events.get(t, 0) / at_risk[t]
        print("  t{:>2}: {:5.3%}  ({:>4} of {:>5})".format(t, h, events.get(t, 0), at_risk[t]))

    steady_num = sum(events.get(t, 0) for t in at_risk if t >= 4 and not 12 <= t <= 15)
    steady_den = sum(at_risk[t] for t in at_risk if t >= 4 and not 12 <= t <= 15)
    steady = steady_num / steady_den
    h13 = events.get(13, 0) / at_risk.get(13, 1)
    print("\nSteady-state hazard (t>=4, no 12-15): {:.3%}".format(steady))
    print("Hazard at tenure 13:                  {:.3%}".format(h13))
    print("Spike ratio:                          {:.2f}".format(h13 / steady))

    revenue = sum(float(r["price_paid"]) for r in snapshot)
    print("\nARPU: {:.2f}".format(revenue / len(snapshot)))


if __name__ == "__main__":
    main()
