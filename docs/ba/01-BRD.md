# Business Requirements Document: Promotion Expiry, Pricing & Churn Analysis

## Document control

| Version | Date | Author | Status |
|---|---|---|---|
| 0.1 | 2026-12-13 | Amey Sawant | Draft |

| Item | Detail |
|---|---|
| Project | Promotion Expiry, Pricing & Churn Analysis |
| Related documents | `docs/ba/00-project-charter.md` |
| Sponsor (persona) | VP Customer Retention |
| Requirements | BR-01 to BR-06 in the Airtable `Requirements` table |
| Status | Draft for review |

> **Disclosure.** Self-directed portfolio project simulating a business-analyst
> engagement. Stakeholders are role-based personas, not real people. Subscriber
> behavior is simulated on real geography (FCC, Census) and real published pricing.

## Business context

A hypothetical community-based fiber operator sells broadband in 44 communities across 8 markets. A community maps to a county and a market maps to a state. Most new subscribers start on a promotional price that is locked for 12 months. In tenure month 13 the promotion ends and the subscriber pays the standard price, which is a large step up. Subscribers can also change package to a higher tier (upgrade) or a lower tier (downgrade), and either change moves revenue. The geography is real: FCC county availability stands in for competition, and US Census ACS 5-year county data gives population, households and income. The subscriber base on top of that geography is simulated from a fixed seed, so the analysis can be checked against a known truth.

## Current state and problem

One blended churn rate is reported for the whole base, and the month a promo expires is invisible inside it. The rate mixes all tenure months, so a spike at the first full-price bill averages away. There is no at-risk denominator, so a count of churners is compared with total subscribers, and the rate falls when the base grows even if risk per account is flat. Upgrades and downgrades are counted as one kind of change, so the downgrade signal is lost. Tenure month is not a reporting dimension, so retention offers are not timed. Metric definitions are not written down, so finance, pricing and analytics produce different churn and ARPU figures from the same data. Finally, a dashboard figure cannot be reproduced from source, so the numbers are not trusted in review.

## Objectives and success criteria

| ID | Objective | Target | Pass rule |
|----|---|---|---|
| O-1 | Report churn as a hazard by tenure month on an at-risk basis | Hazard for tenure months 1 to 24, by market and community | All 24 tenure points present, no blank month; the blended rate appears only for contrast |
| O-2 | Quantify the churn change at the first full-price bill vs a no-promo control | Month-13 hazard at least 2.0× the steady-state hazard | Spike ratio shown for the promo segment and the no-promo segment; the control ratio sits in 0.8× to 1.2× |
| O-3 | Test whether a downgrade predicts churn within 6 months | Downgrade 6-month churn at least 2× the upgrade rate | Both rates computed on changes with full follow-up only, with the counts behind each rate |
| O-4 | Recommend save-offer timing | One tenure month, with the reachable group size and the churn it must prevent | The month falls before the first full-price bill; its observed month-13 churn is stated |
| O-5 | Make every figure reconcile from source to dashboard | Zero difference between the SQL result and the DAX result | Match to displayed precision for hazard, ARPU, adds and drops |
| O-6 | Publish the work | Public site, public repository, complete README | The URL opens without a login; the README explains purpose, method and how to reproduce |

Additional success criteria:

| # | Criterion | Pass rule |
|---|---|---|
| S-1 | SQL hazard and DAX hazard agree | Same value for every tenure month |
| S-2 | At-risk population reconciles to the staged table | Row count and churn count match, difference 0 |
| S-3 | Every Must requirement has at least one passing test | BR-01, BR-02, BR-03 and BR-05 each linked to a passing test case |
| S-4 | Every report page loads in 5 seconds or less | Measured on the reference laptop in Power BI Desktop |
| S-5 | The `Coverage gaps` view is empty for every Must requirement | The Airtable view shows no Must row |

The simulator plants known effects, so the analysis can be checked against them. The current build holds a month-13 spike near 3.6× the baseline, and 6-month churn of about 18.4% after a downgrade vs 5.6% after an upgrade. These values meet the targets in O-2 and O-3.

## Business requirements

| ID | Requirement | Priority | Acceptance criterion |
|---|---|---|---|
| BR-01 | Report churn as hazard by tenure month on an at-risk basis | Must | Dashboard shows hazard by tenure month; blended rate shown only for contrast |
| BR-02 | Show churn at the first full-price bill vs a no-promo control | Must | Spike ratio shown for promo and no-promo segments |
| BR-03 | Compare 6-month churn after downgrade vs upgrade | Must | Rates computed only on changes with full follow-up |
| BR-04 | Recommend save-offer timing | Should | A tenure-month-11 flag is defined, with its observed churn rate at month 13 |
| BR-05 | Every figure reconciles from source to dashboard | Must | SQL and DAX results match to displayed precision |
| BR-06 | Publish site, documentation and dashboard publicly | Should | Vercel URL live; repo public; README complete |

### BR-01 Hazard by tenure month

- One row per account per active month is the fact. The at-risk set at tenure month t is every account active at the start of that tenure month.
- An account that churns in tenure month t counts once, in month t, and is not at risk in a later month.
- The report shows hazard, at-risk accounts and churn events by tenure month, and filters by market, community and promo segment.
- The blended rate stays on the page as a contrast figure, labelled as blended.

### BR-02 The first full-price bill vs a control

- The promo segment is subscribers whose tenure months 1 to 12 carry a promotional price.
- The control segment never had a promo. Its curve is the account-age baseline.
- The page shows both curves, the difference, and one spike ratio per segment.
- A control ratio near 1 shows that the month-13 step in the promo segment is a price effect, not an age effect.

### BR-03 Downgrade vs upgrade

- A downgrade or an upgrade is a dated plan change on the account. Only the first change in the window is measured, so one account cannot move the rate twice.
- The 6-month window starts in the change month.
- Only changes with full follow-up are counted: change month 18 or earlier, or the account churned inside the window.
- The page shows the share of downgraders and upgraders that churn inside the window, with both counts.

### BR-04 Save-offer timing

- The recommendation names one tenure month, the number of accounts reached per year, and the churn the offer must prevent to pay for itself.
- A tenure-month-11 flag marks accounts one month before the price step, with the observed churn rate at month 13 for that flagged group.
- The recommendation states what it does not know: a real save offer's uplift is not measured here.

### BR-05 Reconciliation

- Every figure on the page maps to a definition in this document and to one SQL query.
- Row counts reconcile at each stage: raw extract, staged table, at-risk population, report.
- Units, currency and rounding are stated once and applied everywhere.

### BR-06 Publication

- Public repository with README, charter, BRD and data dictionary.
- Public dashboard page on Vercel with the key views, a PDF export and a method page.
- The `.pbix` file attached to a GitHub Release, because the free Power BI plan cannot create a public embed link.

### Requirement to story map

| Requirement | User story |
|---|---|
| BR-01 | US-01 |
| BR-02 | US-02, US-03 |
| BR-03 | US-04 |
| BR-04 | (no story yet; arrives with the save-offer design) |
| BR-05 | US-05 |
| BR-06 | US-06 |

The live records sit in the Airtable `Requirements` and `User Stories` tables. The `test count` rollup and the `coverage` formula show which requirements still lack a test.

### Priority scheme (MoSCoW)

| Priority | Meaning here |
|---|---|
| Must | In the first release. At least one passing test before release |
| Should | In the release if the Must set is done and tested |
| Could | Listed, not planned |
| Won't | Explicitly out of this release |

## Metric definitions

| Term | Definition |
|---|---|
| Account-month | One active account in one calendar month (one fact_snapshot row) |
| Tenure month t | Months since activation; the first billed month is 1 |
| At risk at t | Account-months at tenure t |
| Churn event | The account's last active month (churned_flag = 1) |
| Churn hazard at t | Churn events at t ÷ at-risk account-months at t |
| Blended churn rate | All churn events ÷ all account-months in a period; shown for contrast only |
| Steady-state hazard | Pooled hazard for tenure ≥ 4, excluding tenure months 12–15 |
| Spike ratio | Hazard at tenure 13 ÷ steady-state hazard, for the same segment |
| Post-change churn | Share of plan changes followed by churn within 6 months, using only changes with full follow-up (change month ≤ 18, or the account churned within the window) |
| ARPU | Average monthly price across active account-months |
| Net adds | Accounts at tenure 1 minus churn events |

Rounding rule: compute at full precision and round only for display. Reconciliation compares unrounded values.

## Out of scope

- Live operator, CRM, billing or network data of any kind, and any personal data.
- Prediction of an individual subscriber's churn, and any model used in production.
- Pricing optimization and price recommendations. The project measures the existing price step.
- Causal claims beyond the observational control group. No experiment was run.
- Campaign execution, discount approval, CRM writes and offer fulfilment.
- Cost to serve, margin by package and network capacity.
- Daily or real-time refresh, streaming data and scheduled cloud refresh.
- Paid tools, paid data, paid embedding and custom domain email.

## Assumptions, risks, and dependencies

| RAID id | Type | Item | Effect on this document |
|---|---|---|---|
| A-01 | Assumption | Subscriber behavior is simulated; effects are planted | Findings show method, not market fact. Stated in every deliverable |
| A-02 | Assumption | Promo lasts 12 months; the first full-price bill is tenure month 13 | Sets the spike-ratio definition and the BR-04 flag |
| A-03 | Assumption | FCC availability is a proxy for competition, not actual subscriptions | Limits the competition-tier claim to a proxy |
| R-01 | Risk | Census API key leaks to GitHub | Key in an environment variable only; check the repo before going public |
| R-02 | Risk | Airtable free cap of 1,000 records is exceeded | Airtable holds BA artifacts only, no fact data |
| R-03 | Risk | Free Power BI cannot create a public embed link | Vercel page, screenshots, PDF and `.pbix` release asset |
| D-01 | Decision | County = community, state = market | Sets the grain of the geography joins |
| D-02 | Decision | Simulate in Python; model and visualize in Power BI | Sets the tool boundary; SQL stays the reconciliation layer |
| D-03 | Decision | Airtable holds BA artifacts only, not fact data | Keeps the base under the record cap |

Dependencies: the FCC and Census raw files must exist before Part 2 cleaning. The simulator must exist before the hazard and change analysis. The SQL layer must agree with the DAX measures before test exit. The public site depends on the deployed dashboard build.

## Glossary

| Term | Definition |
|---|---|
| Hazard | Churn events at tenure month t divided by account-months at risk at tenure month t. A rate per tenure month, not a share of all subscribers |
| At-risk | An account active at the start of the month that can churn in that month. Accounts that churned earlier are not at risk again |
| Tenure month | Months since activation. Month 1 is the first billed month. A 12-month promo covers tenure months 1 to 12 |
| Promo expiry | The end of the promotional price lock. The first bill at the standard price arrives in tenure month 13 |
| Rack rate | The standard, undiscounted list price of the package, charged after the promo ends |
| ARPU | Average revenue per account per month: total recurring price after discount divided by active account-months |
| Adds and drops | Adds are accounts at tenure 1 in the month. Drops are churn events in the month. Net adds = adds - drops |
| Downgrade | A dated plan change to a lower tier, which lowers recurring price |
| Upgrade | A dated plan change to a higher tier, which raises recurring price |
| Control group | Subscribers who never had a promo. Their curve is the account-age baseline |
| Save offer | A retention offer sent to an at-risk account before promo expiry, to prevent the churn at the price step |
| Community | A county in the real geography |
| Market | A state in the real geography |
