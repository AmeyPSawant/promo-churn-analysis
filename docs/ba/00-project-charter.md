# Project Charter: Promotion Expiry, Pricing & Churn Analysis

| Version | Date | Author | Status |
|---|---|---|---|
| 0.1 | 2026-12-13 | Amey Sawant | Draft |

> **Disclosure.** Self-directed portfolio project simulating a business-analyst
> engagement. Stakeholders are role-based personas, not real people. Subscriber
> behavior is simulated on real geography (FCC, Census) and real published pricing.

## 1. Purpose

Customer-retention leaders at a community-based fiber operator report churn as one blended monthly rate. That hides when customers leave. This project measures churn as a hazard against accounts at risk, tests whether churn spikes when promotional pricing expires, and recommends when to intervene.

## 2. Objectives

1. Measure churn by tenure month on an at-risk basis.
2. Quantify the churn change at the first full-price bill vs a no-promo control group.
3. Test whether a downgrade predicts churn within 6 months.
4. Recommend save-offer timing.
5. Deliver a reproducible, documented, publicly reviewable solution.

| ID | Objective | Measure of success |
|---|---|---|
| O-1 | Churn by tenure month, at-risk basis | Hazard reported for tenure months 1 to 24, by market |
| O-2 | Size the first-full-price-bill effect | Month-13 spike ratio against the steady-state hazard, with a no-promo control |
| O-3 | Test the downgrade signal | 6-month churn after a downgrade vs after an upgrade, on changes with full follow-up |
| O-4 | Recommend save-offer timing | One tenure month, the reachable group size and the churn it must prevent |
| O-5 | Reproducible and documented | Every figure reconciles from source to dashboard; each metric has a written definition |

## 3. Scope

**In:** data acquisition and cleaning, subscriber simulation, SQL analysis, Power BI model and dashboard, web site, documentation, testing.

**Out:** live operator data, predictive modeling, causal claims, pricing optimization.

| In scope | Out of scope |
|---|---|
| FCC and Census county data as the real geography | Any live operator, CRM or billing data |
| A simulated subscriber base on that geography | Prediction of an individual subscriber's churn |
| Promo price lock, rack rate and package changes | Pricing optimization or a price recommendation |
| Hazard, spike ratio and post-change churn analysis | Causal claims beyond the observational control group |
| SQL scripts, data dictionary, Power BI model and dashboard | Paid tools, paid data and paid hosting |
| Charter, BRD, requirements, tests, RAID log | Campaign execution and CRM writes |

## 4. Stakeholder personas

| Persona | Interest |
|---|---|
| VP Customer Retention (sponsor) | When and why customers leave |
| Pricing Manager | Cost of promotional price steps |
| Promotions Analyst | Which segments to target |
| Finance partner | Trustworthy, reconcilable numbers |
| Portfolio reviewer | Evidence of method and quality |

## 5. Assumptions and constraints

See RAID Log (A-01 to A-03). Free tools only. No real subscriber data.

| ID | Assumption or constraint | Effect on the project |
|---|---|---|
| A-01 | Subscriber behavior is simulated; effects are planted at known strengths | Findings show method, not market fact. Every deliverable says so |
| A-02 | Promo lasts 12 months; the first full-price bill is tenure month 13 | Parameter in the simulator, documented in the BRD |
| A-03 | FCC availability is a proxy for competition, not actual subscriptions | Stated as a limitation in the method page |
| C-01 | Free tools only: SQL Server, Power BI Desktop, Python, Airtable free plan, GitHub free, Vercel free | No paid connectors, no scheduled cloud refresh, no paid embedding |
| C-02 | Airtable free plan holds 1,000 records per base | Airtable holds BA artifacts only, not fact data |
| C-03 | Free Power BI cannot create a public embed link | Vercel-hosted page with screenshots and a PDF, plus the .pbix as a GitHub Release asset |
| C-04 | No production access and no real stakeholders | Requirements come from personas and public data |

## 6. Deliverables

| # | Deliverable | Location |
|---|---|---|
| D-1 | Project charter | `docs/ba/00-project-charter.md` |
| D-2 | Business requirements document (BRD) | `docs/ba/01-BRD.md` |
| D-3 | Functional requirements document (FRD) and technical requirements document (TRD) | `docs/ba/` |
| D-4 | Data mapping and data dictionary | Airtable `Data Dictionary`, `Data Sources` |
| D-5 | Test plan and test cases | Airtable `Test Cases` |
| D-6 | Requirements traceability matrix | Airtable `Requirements` links and `Coverage gaps` view |
| D-7 | UAT sign-off | `docs/ba/` |
| D-8 | Deployment runbook | `docs/` |
| D-9 | Power BI project and dashboard | `.pbix`, plus the public page |
| D-10 | Project web site | Vercel URL |
| D-11 | GitHub repository | Public repo with README and release asset |
| D-12 | RAID log | Airtable `RAID Log` |

## 7. Milestones

| Part | Work | Exit condition |
|---|---|---|
| Part 1 | Setup and acquisition | Base built, charter and BRD written, raw data in `data/raw/` |
| Part 2 | Cleaning | Clean tables in Power Query, data quality notes recorded |
| Part 3 | Simulation and SQL | Simulated subscribers, hazard and change analysis in SQL |
| Part 4 | Model and dashboard | Semantic model, DAX measures, dashboard pages |
| Part 5 | Testing | Test cases run, defects raised and closed, coverage gaps empty for Must items |
| Part 6 | Deployment | Site live, repo public, runbook written |

## 8. Approval

| Persona | Decision | Date |
|---|---|---|
| VP Customer Retention (sponsor) | Approve charter | |
| Pricing Manager | Review scope and pricing assumptions | |
| Finance partner | Review metric definitions | |

> Simulation notice: the personas are role-based, the subscriber data is simulated, and no real customer, employee or company data is used.
