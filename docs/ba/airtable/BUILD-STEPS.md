# Promo Churn - BA Workbench: build and workbench steps

Covers Step 1.3 (traceability and RAID in Airtable), Step 1.4 (charter and BRD, load requirements and stories), Step 1.4b (copy the files into the repo and push to GitHub for the first time), Step 1.5 (accumulate the data) and Step 1.6 (exit checklist).

## 0. Start the base

1. Sign in at airtable.com. Go to https://airtable.com/create, or **Create** > **Start from scratch** on the home screen.
2. If the AI builder prompt opens, close it (**Skip** / **X**). Do not use a template.
3. Name the base exactly: `Promo Churn - BA Workbench`.
4. Airtable makes `Table 1`. Click the table name and rename it to `Requirements`.
5. Delete the example fields you do not need: `Notes`, `Assignee`, `Attachments`, and any rollup field such as `Attachment Sum.` Keep `Name` (you rename it in step 1) and `Status`.

## 1. Build the tables

Fast way: import the CSV files in this folder.

For each file: click **Add or import** (left sidebar, under the table list) > **CSV file** > choose the file. Airtable names the new table after the file and makes the first column the primary field. Rename the table if the name is not exact.

| File | Table name |
|---|---|
| Requirements.csv | Requirements |
| User Stories.csv | User Stories |
| Data Sources.csv | Data Sources |
| Data Dictionary.csv | Data Dictionary |
| Test Cases.csv | Test Cases |
| Defects.csv | Defects |
| RAID Log.csv | RAID Log |

Then set the field types. Click the field header > **Edit field** > **Field type**.

- `Requirements.type` > **Single select**: Business, Functional, Non-functional, Data
- `Requirements.priority` > **Single select**: Must, Should, Could, Won't
- `Requirements.status` > **Single select**: Draft, Approved, Implemented, Verified
- `Data Sources.origin` > **Single select**: Real, Derived, Simulated
- `Data Dictionary.origin` > **Single select**: Real, Derived, Simulated
- `Test Cases.type` > **Single select**: Data quality, Reconciliation, DAX, UAT, Web
- `Test Cases.result` > **Single select**: Not run, Pass, Fail
- `Defects.severity` > **Single select**: Critical, High, Medium, Low
- `Defects.status` > **Single select**: Open, In progress, Fixed, Closed
- `Test Cases.evidence` > **Attachment**
- Date fields (`run date`, `found date`, `fixed date`, `version or as-of date`, `access date`) > **Date**
- Long text (`description`, `steps`, `acceptance_criteria`, `mitigation`) > **Long text**

Note on the User Stories import: the `requirement` column holds BR ids. It imports as text. You replace it with a real link field in Step 1.3, part A, so the links point at the Requirements records.

---

# Step 1.3: Traceability and RAID in Airtable

## A. Create the link fields first

The rollup depends on a real link between Requirements and Test Cases, so build that first.

1. Open the `Requirements` table. At the right end of the header row, click **+** and name the field `linked tests`.
2. In the field-type dropdown, choose **Link to another record**.
3. Under "Select a table to link to", choose `Test Cases`.
4. Leave **Allow linking to multiple records** on and **Create a linked record field in Test Cases** checked. Click **Create field**.
5. Open `Test Cases`. A new field named `Requirements` now exists. Click the small arrow on its header > **Edit field**, rename it `requirement`, and save.

Airtable creates link fields in pairs. If you earlier made a separate `requirement` field in Test Cases by hand, it is not connected to anything. Delete it (header arrow > **Delete field**) and rebuild it using steps 1 to 5.

If a dialog named **Add lookup fields?** opens after you create a link field, click **Cancel**. The link field stays. No lookup fields are added.

Repeat the same pattern for these pairs, renaming the auto-created reverse field each time:

| Create in | Field name | Links to | Rename the reverse field to |
|---|---|---|---|
| Requirements | `linked stories` | User Stories | `requirement` |
| Defects | `test case` | Test Cases | `defects` |
| Data Dictionary | `source` | Data Sources | `dictionary entries` |

One exception: for `Data Dictionary.source`, turn **Allow linking to multiple records** OFF. One column comes from one source.

Check: `Requirements` has `linked stories` and `linked tests`. `User Stories` and `Test Cases` each have one `requirement` field. `Defects` has `test case` and `Test Cases` has `defects`. `Data Dictionary` has `source` and `Data Sources` has `dictionary entries`. Rename any field that Airtable suffixed, for example `requirement 2`, back to the exact name.

## B. Rollup field `test count`

1. In `Requirements`, click **+**, name it `test count`, and choose **Rollup**.
2. In "Select a linked record field", pick `linked tests`.
3. In "Select a field from Test Cases to roll up", pick `tc_id`.
4. In the aggregation dropdown, choose **COUNTA(values)**, then click **Create field**.

This counts how many test cases are linked to each requirement. It shows 0 for now.

## C. Formula field `coverage`

1. Click **+**, name it `coverage`, and choose **Formula**.
2. In the formula box, type this yourself:

```
IF({test count}>0,"Covered","GAP")
```

Typing `{` opens an autocomplete list of your fields. If you paste from a document, the quotes can turn curly, and curly quotes break the formula, so retype them. Make sure `{test count}` matches your rollup name exactly, including capitalization.

3. Click **Create field**. Every requirement now shows `GAP`. That is correct until tests are linked in Part 5.

## D. The `Coverage gaps` view

1. In the left sidebar, find the list of views under the table name. It starts with `Grid view`.
2. Click **Create new...** or the **+**, choose **Grid**, name it `Coverage gaps`, and click **Create new grid view**.
3. In the top toolbar, click **Filter** > **+ Add condition**.
4. Set the first dropdown to `coverage`, the second to `is`, and type `GAP` in the box.
5. Optionally click **Hide fields** and keep only: req_id, title, type, priority, status, test count, coverage.

This view is your to-do list for testing. At the end it must be empty for every Must requirement.

## E. RAID log: field types, then the 9 starter entries

1. In `RAID Log`, make `type` a **Single select** with options Risk, Assumption, Issue, Decision. If it is a text field, click the header arrow > **Edit field**, change the type, and Airtable converts the existing values.
2. Make `impact` a **Single select** (High, Medium, Low) and `status` a **Single select** (Open, Mitigated, Closed).
3. The 9 rows are already in `RAID Log.csv`. If you imported that file, check the count: R-01 to R-03, A-01 to A-03, D-01 to D-03.
4. If you did not import the file: click the first cell of the first empty row, then paste the rows below. If Airtable asks whether to add records, confirm. If nothing happens, type the first few by hand.

```
id	type	description	impact	mitigation	status
R-01	Risk	Census API key leaks to GitHub	High	Key in environment variable only, .env in .gitignore, search repo for the first 8 characters before going public, request a new key if exposed	Open
R-02	Risk	Airtable free cap (1,000 records) exceeded	Medium	Keep fact data out, check the record count weekly, export and archive closed items	Open
R-03	Risk	Free Power BI cannot create a public embed link	Medium	Vercel-hosted web dashboard plus screenshots, PDF export, and .pbix as a GitHub Release asset	Open
A-01	Assumption	Subscriber behavior is simulated; effects are planted	High	Disclosed in README, charter, and dashboard Method page	Open
A-02	Assumption	Promo lasts 12 months; first full-price bill is tenure month 13	Medium	Parameterized in simulator and documented in BRD	Open
A-03	Assumption	FCC availability is a proxy for competition, not actual subscriptions	Medium	State as a limitation in methodology	Open
D-01	Decision	County = community, state = market	Low	Both FCC and Census publish at county level, so joins are clean	Closed
D-02	Decision	Simulate in Python; model and visualize in Power BI	Low	Stateful month-by-month loop is impractical in M	Closed
D-03	Decision	Airtable holds BA artifacts only, not fact data	Low	Free-plan record cap	Closed
```

The field name is `mitigation`, not `mitigation or rationale`. Keep the field name exact even though the pasted header says more.

---

# Step 1.4: Charter and BRD

## 1. Create the files

In Solution Explorer, switch to Folder View (the toggle icon in its toolbar).

Right-click `docs/ba` > **Add** > **New File...** (or **New Item...**), name it `00-project-charter.md`, and repeat for `01-BRD.md`.

Both files are already written in `docs/ba/`. Copy them into your repo at the same paths. Visual Studio does not preview Markdown by default. Check the rendering after you push to GitHub, or install a Markdown editor from **Extensions** > **Manage Extensions**.

Paths:
- `docs/ba/00-project-charter.md`
- `docs/ba/01-BRD.md`

## 2. Charter, section by section

The charter uses this skeleton. Replace the version date and author if they change.

```markdown
# Project Charter: Promotion Expiry, Pricing & Churn Analysis

| Version | Date | Author | Status |
|---|---|---|---|
| 0.1 | 2026-12-13 | Amey Sawant | Draft |

> **Disclosure.** Self-directed portfolio project simulating a business-analyst
> engagement. Stakeholders are role-based personas, not real people. Subscriber
> behavior is simulated on real geography (FCC, Census) and real published pricing.

## 1. Purpose
## 2. Objectives
## 3. Scope
## 4. Stakeholder personas
## 5. Assumptions and constraints
## 6. Deliverables
## 7. Milestones
```

Keep those 7 sections and those headings. Do not rename them. The disclosure line stays at the top, above section 1.

## 3. BRD, section by section

Create `01-BRD.md` with these headings, in this order:

1. `## Document control` - the same version table as the charter.
2. `## Business context` - 3 to 4 sentences about a hypothetical community-based fiber operator that sells on 12-month promotional price locks, then moves customers to the standard price.
3. `## Current state and problem` - one blended churn rate is reported, and the month a promo expires is invisible inside it.
4. `## Objectives and success criteria` - table of O-1 to O-6, each with a measurable target and a pass rule.
5. `## Business requirements` - table of BR-01 to BR-06, with priority and acceptance criterion.
6. `## Metric definitions` - the 11 terms, copied exactly. This is the most important section: your SQL and DAX must follow these definitions.
7. `## Out of scope`
8. `## Assumptions, risks, and dependencies` - link to the RAID Log ids A-01 to A-03, R-01 to R-03, D-01 to D-03.
9. `## Glossary` - hazard, at-risk, tenure month, promo expiry, rack rate, ARPU, adds and drops.

## 4. Load requirements and stories into Airtable

### 4.1 Requirements

`Requirements.csv` holds BR-01 to BR-06: req_id, title, type = Business, priority, status = Draft. The acceptance criterion is in `description`.

Check the import:

1. `Requirements` shows 6 rows: BR-01 to BR-06.
2. `test count` reads 0 and `coverage` reads `GAP` on every row.
3. `Coverage gaps` shows all 6 rows.

If BR-01 to BR-06 already existed, do not import a second copy. Compare the two tables, keep one, and delete the other.

### 4.2 User Stories

`User Stories.csv` holds US-01 to US-06.

The file carries a `requirement` column with the BR id for each story. Text values become links only if the link field already exists. So:

1. Make sure the `requirement` link field exists in `User Stories` (Step 1.3, part A).
2. Import the file, or paste the rows into the existing table.
3. If the import made a plain text field named `requirement` beside the link field, the link field is the one with a record picker. Delete the text one.
4. Check each cell: US-01 shows BR-01, US-02 shows BR-02, US-03 shows BR-02, US-04 shows BR-03, US-05 shows BR-05, US-06 shows BR-06.

BR-04 has no story. That is deliberate: BR-04 is a Should requirement, and its story arrives with the save-offer design in Part 4.

## 5. Commit and push

Do the copy step below first, then commit and push. The full first-time push is in Step 1.4b.

---

# Step 1.4b: Copy the files into the repo, then push to GitHub

Git can only sync files that sit inside the repo folder `D:\Projects\promo-churn-analysis`. Your CSV files are at another place on the computer, so git cannot see them. Copy them in, then work only on the copies inside the repo.

## 1. Put each file at the right path

Make the folder `docs\ba\airtable\` first: right-click `docs\ba` in Solution Explorer (Folder View) > **Add** > **New Folder**, and name it `airtable`.

| File in this chat folder | Path in your repo |
|---|---|
| `docs/ba/00-project-charter.md` | `docs\ba\00-project-charter.md` |
| `docs/ba/01-BRD.md` | `docs\ba\01-BRD.md` |
| `airtable-workbench/Requirements.csv` | `docs\ba\airtable\Requirements.csv` |
| `airtable-workbench/User Stories.csv` | `docs\ba\airtable\User Stories.csv` |
| `airtable-workbench/Data Sources.csv` | `docs\ba\airtable\Data Sources.csv` |
| `airtable-workbench/Data Dictionary.csv` | `docs\ba\airtable\Data Dictionary.csv` |
| `airtable-workbench/Test Cases.csv` | `docs\ba\airtable\Test Cases.csv` |
| `airtable-workbench/Defects.csv` | `docs\ba\airtable\Defects.csv` |
| `airtable-workbench/RAID Log.csv` | `docs\ba\airtable\RAID Log.csv` |
| `airtable-workbench/BUILD-STEPS.md` | `docs\ba\airtable\BUILD-STEPS.md` |
| `data/raw/plans_raw.csv` | `data\raw\plans_raw.csv` |

How to copy on Windows: download the file from the chat, open the download folder and the repo folder side by side in File Explorer, then drag the file across. Do not change a file name: Airtable names the base and the tables from these files.

When the copies are in the repo, delete or archive the old copies outside the repo. Two copies drift, and you will edit the wrong one.

## 2. Check `.gitignore` before the first commit

Your `.gitignore` already has these lines: `.env`, `.vs/`, `.venv/`, `__pycache__/`, `*.pyc`, `*.db`, `*.pbix`. That is correct. Keep them:

- `.env` holds your Census API key. It must never reach GitHub (risk R-01).
- `*.pbix` stays out of git history. The Power BI file goes out as a GitHub Release asset.

Add one line now if an FCC file is over about 50 MB (Step 1.5, part B):

```
data/raw/fcc/
```

The Spell Checker warnings on `.venv`, `__pycache__` and `.pbix` are spelling only. They do not stop a commit. To clear them, right-click the file > **Spell Checker**.

## 3. First commit and first push

Your repo has no commit yet: `.gitignore` and `README.md` show `U` (untracked). Do this once. After that, every step is only Commit All and Push.

### Option A: Visual Studio

1. Save every file: **Ctrl+Shift+S**.
2. **View** > **Git Changes**. The list shows your new files.
3. Check that `.env` is **not** in the list. If it is, stop and fix `.gitignore` first.
4. Type the message: `docs: add charter, BRD and Airtable import files`
5. Click **Commit All**.
6. The window now shows **Publish to GitHub**, because the repo has no remote yet. Click it.
7. Sign in to GitHub if Visual Studio asks.
8. Repository name: `promo-churn-analysis`. Visibility: **Public**. Click **Publish**.
9. Open github.com and check the repo: the files are there, and `docs/ba/00-project-charter.md` renders as a page, not as raw text.

### Option B: terminal (use this if the Publish button is missing)

```powershell
cd D:\Projects\promo-churn-analysis
git add .
git status
```

Read the `git status` output. `.env`, `.venv` and any `.pbix` file must **not** be in the staged list. Then:

```powershell
git commit -m "docs: add charter, BRD and Airtable import files"
```

Make an empty repo on github.com first: **+** > **New repository**, name `promo-churn-analysis`, **Public**, and do not add a README, a .gitignore or a licence. Then:

```powershell
git remote add origin https://github.com/<your-username>/promo-churn-analysis.git
git branch -M main
git push -u origin main
```

When a window asks you to sign in, sign in to GitHub in the browser. If it asks for a password, paste a personal access token, not your account password. Make one at github.com > **Settings** > **Developer settings** > **Personal access tokens** > **Tokens (classic)** > **Generate new token**, tick `repo`, copy the token, and paste it as the password. Keep the token out of the repo.

## 4. Push after the first time

1. **View** > **Git Changes**.
2. Write a short message, for example `docs: add data sources and plans`.
3. Click **Commit All**.
4. Click **Push** (the up-arrow). The branch name shows how many commits are ahead; push when it says ahead.

Check the repo on github.com after each push. If a file is missing, it is outside the repo folder or it is listed in `.gitignore`.

---

# Step 1.5: Accumulate the data

## A. Census, checked properly

Run `python src/fetch_census.py`, then confirm that `data/raw/census_acs5_county.csv` exists.

Do not open or save this file in Excel. Excel strips leading zeros from FIPS codes (`01001` becomes `1001`) and can silently overwrite the file. To inspect it, use Visual Studio (**File** > **Open** > **File...**) or PowerShell:

```powershell
Get-Content data\raw\census_acs5_county.csv -TotalCount 5
```

Checks, in Python or by eye:

1. About 3,200 rows.
2. Every `county_fips` is 5 characters.
3. Look for large negative numbers in `median_income`. Those are Census codes for unavailable estimates. Count them and note the number for Part 2.

## B. FCC downloads

There is no "Nationwide data" tab on the page now. It has three tabs: **By State**, **By Provider** and **Challenges**. Stay on **By State**. The nationwide summary files are in the **Summary** panel on the left, not behind a tab.

1. Open https://broadbandmap.fcc.gov/data-download (or **Data Download** in the top navigation).
2. Keep the **By State** tab.
3. Set **Availability Data As Of** to **Jun 30, 2026 (latest)** with the dropdown at the top left. Write down this as-of date: it goes into the DS-01 and DS-02 notes.
4. In the **Summary** panel on the left, click the small download (cloud) icon on these two rows:
   - `Fixed Broadband Summary by Geography Type` > `State, County, Congressional District, Tribal Areas, CBSA (MSA)` > **Fixed Broadband Summary by Geography Type - Other Geographies**. You get `bdc_us_fixed_broadband_summary_by_geography_<as-of>_<revision>.zip`.
   - `Provider Summary by Geography Type` > **Provider Summary** file. You get `bdc_us_provider_summary_by_geography_<as-of>_<revision>.zip`.
5. Do not use the **State** panel on the right and do not pick a state. That panel holds per-location rows for one state, and you do not need them. You need the county summary rows only.
6. Unzip both zip files into `data/raw/fcc/`. Rename the two CSVs to `fcc_fixed_summary_2026-06-30.csv` and `fcc_provider_summary_2026-06-30.csv`.
7. Click **Data Spec. for BDC Public Data Downloads** (top right) and save the specification in `docs/` as `bdc-data-downloads-output.pdf`. It lists every column. Put the file name in the DS-01 and DS-02 notes.
8. Both files hold many geography types. You need only the county rows. Make the county extracts now, with the commands in B.2.

File sizes: if a file is over about 50 MB, add `data/raw/fcc/` to `.gitignore` and write the download steps in `data/raw/README.md`.

Capture the headers. In the Visual Studio terminal, run this for each file:

```powershell
Get-Content data\raw\fcc\<filename>.csv -TotalCount 3
```

Keep the output. Those are the real column names you clean against later.

The real columns in the Jun 30, 2026 files:

- `fcc_fixed_summary_2026-06-30.csv`: `area_data_type, geography_type, geography_id, geography_desc, geography_desc_full, total_units, biz_res, technology, speed_02_02, speed_10_1, speed_25_3, speed_100_20, speed_250_25, speed_1000_100`
- `fcc_provider_summary_2026-06-30.csv`: `geography_type, geography_id, geography_desc, data_type, provider_id, res_st_pct, bus_iv_pct`

Two things to know about these files:

- `geography_type` uses `National`, `State`, `County`, `Congressional District`, `Tribal` and `CBSA (MSA)`. There is no `Nationwide` value.
- The fixed summary is wide: one row per area, per `biz_res` (R = residential, B = business) and per `technology`. The `speed_*` columns are shares from 0 to 1 of `total_units`, not counts. For one number per county, use `biz_res = R` and `technology = Any Technology`, and read `speed_100_20` (share of residential units that can get 100/20 Mbps).
- The provider summary is long: one row per area and provider. `res_st_pct` is the share of residential units that provider serves there.

## B.2 Make the county extracts

1. Check that county ids are 5-character FIPS codes, like the Census file:

```powershell
Import-Csv data\raw\fcc\fcc_fixed_summary_2026-06-30.csv |
  Where-Object { $_.geography_type -eq 'County' } |
  Select-Object -First 3 area_data_type, geography_id, geography_desc, technology, biz_res, speed_100_20 |
  Format-Table -AutoSize
```

2. Write the fixed summary county extract:

```powershell
Import-Csv data\raw\fcc\fcc_fixed_summary_2026-06-30.csv |
  Where-Object { $_.geography_type -eq 'County' -and $_.area_data_type -eq 'Total' -and $_.biz_res -eq 'R' -and $_.technology -eq 'Any Technology' } |
  Export-Csv data\raw\fcc\fixed_county_2026-06-30.csv -NoTypeInformation
```

3. Write the provider summary county extract:

```powershell
Import-Csv data\raw\fcc\fcc_provider_summary_2026-06-30.csv |
  Where-Object { $_.geography_type -eq 'County' -and $_.data_type -eq 'Fixed Broadband' } |
  Export-Csv data\raw\fcc\provider_county_2026-06-30.csv -NoTypeInformation
```

4. Count the rows and the providers per county:

```powershell
$fixed = Import-Csv data\raw\fcc\fixed_county_2026-06-30.csv
$prov  = Import-Csv data\raw\fcc\provider_county_2026-06-30.csv
"fixed rows: $($fixed.Count)"
"provider rows: $($prov.Count)"
"counties with a fixed row: $(($fixed.geography_id | Sort-Object -Unique).Count)"
"providers per county, top 5:"
$prov | Group-Object geography_id | Sort-Object Count -Descending |
  Select-Object -First 5 Name, Count | Format-Table -AutoSize
```

The `Total` filter gave 3,232 fixed rows and 3,232 unique counties on 14 Dec 2026. A join on county is safe when those two numbers match.

The first run on 14 Dec 2026 gave 12,165 fixed rows, about 4 per county. The cause is `area_data_type`: the file also splits every area into `Total`, `Urban`, `Rural` and `Tribal`. Use `Total` only, as in step 2. If you skip this filter, a join on county gives 4 rows per county and the counts are wrong.

The provider file gave 45,366 rows, about 15 providers per county. That is the shape you want: one row per county and provider.

5. File sizes, measured 14 Dec 2026: fixed summary 86.4 MB, provider summary 36.0 MB, fixed county extract 2.1 MB, provider county extract 3.3 MB.

Both raw files are under the 100 MB limit, so GitHub would take them. Do not commit them. 122 MB in git makes every clone slow, and the files can be downloaded again. Commit the two county extracts and keep the raw files on your disk. Add these lines to `.gitignore`:

```
data/raw/fcc/fcc_fixed_summary_2026-06-30.csv
data/raw/fcc/fcc_provider_summary_2026-06-30.csv
```

6. Create `data/raw/README.md` so the raw files can be rebuilt. Paste this and change nothing that you have not checked:

```markdown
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
```

## C. ISP price labels

### C.1 Pick the ISP

You need a fiber ISP that (a) shows four speed tiers, (b) publishes a **Broadband Facts** label for each plan, and (c) states an introductory rate with a fixed number of months. Point (c) is the one that matters: your project is about the bill jump when a promo ends, so the price ladder must show a real promo end.

Try these in order and stop at the first whose label page loads and shows `is an introductory rate: Yes`:

1. Frontier Fiber
2. Verizon Fios
3. Ziply Fiber
4. AT&T Fiber
5. Any regional fiber ISP. Search `<ISP name> broadband facts label` or `<ISP name> broadband labels`.

How to find the labels:

1. Search `<ISP name> broadband labels`. Most ISPs keep one page with a label file for every plan. That page needs no address.
2. If the labels sit behind the plan pages, note that some sites ask for an address first. Use a public address in a served area (a library, a city hall), not your home address.
3. Open the label itself. It is a short page or a PDF titled **Broadband Facts**, with the ISP name and the plan name at the top.

If the first ISP shows no introductory rate, or needs a US address you cannot give, move to the next one. Do not invent a promo.

### C.2 Get four labels

1. Take four residential fiber plans: about 300, 500, 1000 and 2000 Mbps download. Take the nearest the ISP sells.
2. One row per plan. Do not add business, mobile-only or TV/phone bundles.
3. Keep the ISP name the same in all four rows. That set is your price ladder. Add a second ISP later only as a cross-check.

### C.3 What to record

The label has three price lines. Copy them, do not compute them:

| Label line | CSV column | Rule |
|---|---|---|
| **Monthly Price** (when `This monthly price is an introductory rate` is **Yes**) | `promo_price` | Digits and a dot only, for example `44.99`. No `$` and no comma. |
| **Time the introductory rate applies** | `promo_months` | A whole number of months, for example `12`. If the label says `NA` or has no introductory rate, write `0`. |
| **Monthly price after the introductory rate** | `price_after_promo` | Digits and a dot only, for example `64.99`. If the label gives no after-price, leave the cell empty and do not estimate. |
| **Plan name** at the top of the label | `plan_name` | Copy it exactly, for example `Fiber 1 Gig` or `Internet 500`. |
| **Download Speed** and **Upload Speed** | `speed_down_mbps`, `speed_up_mbps` | Round to the nearest whole number, for example `940`, `880`. |
| The address of the label page or PDF | `label_url` | One link per plan. Use the plan page that shows the label, or the PDF itself. Not the home page and not one link for all four rows. |
| Today's date | `accessed_date` | `2026-12-14` format, year first. |

Rules that keep the file honest:

- Record the **Monthly Price** as printed. Do not take off a fee, and do not add equipment, install or tax. Those go in `Additional Charges & Terms`, and this CSV has no column for them.
- If the price needs autopay or paperless billing, the plan is usable, but write the condition in `plan_name`, for example `Internet 1 Gig (autopay price)`. Do not subtract the discount yourself.
- Skip a plan that needs a contract longer than 4 months with a big early termination fee. It adds a second reason to stay, and you would not know which reason drives the churn.
- At least one of your four plans must show `promo_months` of 12. The project assumes a 12-month promo (A-02), so the ladder must show that in the real market. If no plan shows 12, pick another ISP.
- Every number must come from a label you opened. No placeholder, no average, no memory.
- If two plans have the same speed, keep the cheaper one and note nothing. Keep one row per speed tier.

Labels come in two wordings. One is a small table with three rows: `This monthly price is an introductory rate: Yes`, `Time the introductory rate applies: 12 months`, `Monthly price after the introductory rate: $64.99`. The other is a sentence, for example `This is a 12 month introductory rate. The post-introductory rate is $105 and subject to change.` Both give the same three numbers. Read the sentence twice if the numbers are in it.

If a label says the monthly price is **not** an introductory rate, write the monthly price in both price columns and `0` in `promo_months`. That plan has no promo. Use it only as a cross-check, not as one of your four ladder plans.

### C.4 Fill the CSV

`data/raw/plans_raw.csv` already has the header in this folder. Copy the file into your repo, keep the header line, and add your 4 rows under it. Use a plain text editor or Visual Studio. Do not open it in Excel: Excel drops the leading zeros on nothing here, but it rewrites the header and the quotes.

```
isp,plan_name,speed_down_mbps,speed_up_mbps,promo_price,promo_months,price_after_promo,label_url,accessed_date
Frontier,Fiber 500,500,500,<promo>,12,<after>,https://<label page>,2026-12-14
```

Replace each `<...>` with the label value. Keep the column order. Put no comma inside a value.

### C.5 Check the file

```powershell
$p = Import-Csv data\raw\plans_raw.csv
"rows: $($p.Count)"
$p | Select-Object isp, plan_name, speed_down_mbps, promo_price, promo_months, price_after_promo | Format-Table -AutoSize
$p | Where-Object { [double]$_.price_after_promo -lt [double]$_.promo_price } | Select-Object plan_name
$p | ForEach-Object { "{0}: jump {1}%" -f $_.plan_name, [math]::Round((([double]$_.price_after_promo / [double]$_.promo_price) - 1) * 100, 1) }
```

Checks:

1. `rows` is 4.
2. The second table shows 4 different speeds and no empty price.
3. The third command returns nothing. After-promo must be higher than promo. If a row appears, the two prices are swapped.
4. The last command prints the jump for each plan. Note the range. It is your evidence that the promo end is a real price shock, and it goes into the BRD and the charter risk list.

Keep the label pages open until the file is checked. If a number is wrong later, you cannot find the label again.

### C.6 If you use the machine-readable label file

Some ISPs publish one CSV with every label instead of one page per plan. Frontier's file is `consumerLabel.csv`. It is easier to work with, but read the mapping below before you copy a number.

Put the file in `data/raw/labels/` with a dated name: `data/raw/labels/consumerLabel_frontier_2026-12-14.csv`. This folder sits next to `data/raw/fcc/`.

The download sits in the repo root as `consumerLabel.csv`. Run this from the repo root. It makes the folder, moves the file to the new name, checks the copy, and removes the old file from the repo:

```powershell
$dest   = 'data\raw\labels'
$name   = 'consumerLabel_frontier_2026-12-14.csv'
$target = Join-Path $dest $name

New-Item -ItemType Directory -Force $dest | Out-Null

# Look for the file in the repo root first, then in Downloads.
$src = @('.', "$HOME\Downloads") | ForEach-Object { Join-Path $_ 'consumerLabel.csv' } |
  Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $src) { throw 'consumerLabel.csv not found in the repo root or in Downloads.' }
if (Test-Path $target) { throw "$target already exists. Delete it first if you want to move the file again." }

Copy-Item $src $target
$rows = (Import-Csv $target).Count
if ($rows -lt 1000) { Remove-Item $target; throw "Only $rows rows in the copy. The copy failed. Try again." }

Get-FileHash $src, $target -Algorithm SHA256 | Format-Table Hash, Path -AutoSize

if ($src -like '*\Downloads\*') {
  "Original stays in Downloads: $src"
} else {
  Remove-Item $src
  "Original removed from the repo: $src"
}
"Done: $target ($rows rows)"
```

Check three things in the output:

1. The two SHA256 hashes are the same.
2. The last line says `Done:` and a row count.
3. `git status` does not list `consumerLabel.csv` in the repo root any more.

Commit the dated file. It is 411 KB and it is the evidence for the four prices. Do not open it in Excel and save it, because Excel can change the numbers.

All examples below come from one real row: Fiber 2 Gig Internet, 12-month promo.

| `plans_raw.csv` column | Field in the label file | Example |
|---|---|---|
| `isp` | `provider_name` | Frontier Communications |
| `plan_name` | `service_plan_name` | Fiber 2 Gig Internet |
| `speed_down_mbps` | `typical_download_speed` divided by 1000 | 2341640 → 2342 |
| `speed_up_mbps` | `typical_upload_speed` divided by 1000 | 2375960 → 2376 |
| `promo_price` | `monthly_price` | 69.99 |
| `promo_months` | `intro_rate_time` | 12 |
| `price_after_promo` | `intro_rate_price` | 74.99 |
| `label_url` | the URL of the CSV, or the page you downloaded it from | https://frontier.com/pages/consumerlabels |
| `accessed_date` | the day you downloaded it | 2026-12-14 |

Three warnings:

1. **The two price fields are swapped in this file.** The FCC specification says `monthly_price` is the price *without* the introductory rate, and `intro_rate_price` is the price *during* the intro. Frontier does the opposite: on every row with `intro_rate = Yes`, `intro_rate_price` is the **higher** number. Example: Fiber 500, `monthly_price` 19.99 and `intro_rate_price` 64.99. Take `monthly_price` as the price the customer pays first and `intro_rate_price` as the price after the promo, as the table says. Write the contradiction in the `rules` cell of the Data Dictionary for `promo_price`, and log it as a defect: the source does not follow the published field spec.
2. **The speeds are in kbps, not Mbps.** The specification asks for Mbps. `2341640` is 2341.64 Mbps, not 2.3 million Mbps. Divide by 1000 and round. Log this in the same defect as warning 1.
3. **The file holds one row per market.** `Fiber 500 Internet` appears with `monthly_price` from 19.99 to 104.99. A price is only valid for its own market. Do not mix rows from different markets into one ladder, and check one row against the visual label.

These three points are good material for the report. They are the kind of thing a BA finds when a supplier does not follow its own spec.

First, list the plan names. This tells you the real names to use:

```powershell
$l = Import-Csv 'data\raw\labels\consumerLabel_frontier_2026-12-14.csv'
$l | Where-Object { $_.connection_type -eq 'Fixed' } |
  Group-Object service_plan_name | Sort-Object Count -Descending |
  Format-Table Count, Name -AutoSize
```

Next, show each plan's promo length and its most common price triple. Use the four names from the list above:

```powershell
$want = 'Fiber 500 Internet','Fiber 1 Gig Internet','Fiber 2 Gig Internet','Fiber 5 Gig Internet'
$l | Where-Object { $_.service_plan_name -in $want -and $_.intro_rate -eq 'Yes' } |
  Group-Object { '{0}|{1}|{2}|{3}' -f $_.service_plan_name, $_.intro_rate_time, $_.monthly_price, $_.intro_rate_price } |
  Sort-Object @{e={($_.Name -split '\|')[0]}}, @{e='Count';Descending=$true} |
  Select-Object @{n='Plan';e={($_.Name -split '\|')[0]}},
                @{n='Months';e={($_.Name -split '\|')[1]}},
                @{n='Promo';e={($_.Name -split '\|')[2]}},
                @{n='After';e={($_.Name -split '\|')[3]}},
                Count,
                @{n='DownMbps';e={[int]($_.Group[0].typical_download_speed / 1000)}},
                @{n='UpMbps';e={[int]($_.Group[0].typical_upload_speed / 1000)}},
                @{n='unique_plan_id';e={$_.Group[0].unique_plan_id}} |
  Format-Table -AutoSize
```

The `Count` column is the number of markets with that price. The top row for each plan is the common price. Use that row, and keep its `unique_plan_id`.

Check one plan row against a visual label. Run this for the row you pick:

```powershell
$l | Where-Object { $_.unique_plan_id -eq 'PASTE_ID_HERE' } |
  Select-Object service_plan_name, monthly_price, intro_rate_time, intro_rate_price, typical_download_speed, typical_upload_speed | Format-List
```

Open the ISP page and read the label for that plan. The three numbers must match.

Keep the `unique_plan_id` of each row you use. It is the only way to find that exact label again.

## D. Register the sources in Airtable

`Data Sources.csv` already holds DS-01 to DS-05. Fill the notes as you collect:

| ds_id | name | publisher | origin | Notes to fill in |
|---|---|---|---|---|
| DS-01 | FCC fixed broadband summary by geography | FCC | Real | URL, as-of version, access date, raw file name |
| DS-02 | FCC provider summary by geography | FCC | Real | Same |
| DS-03 | ACS 5-year, B19013 and B11001, county | Census Bureau | Real | Vintage year, API endpoint without the key, raw file name |
| DS-04 | ISP broadband labels | The ISP(s) | Real | Each label URL and access date |
| DS-05 | Simulated subscriber base | You | Simulated | Script path (`src/...`, written in Part 3) |

---

# Step 1.6: Exit checklist

Check each item before you move on:

- [x] The Airtable `Coverage gaps` view shows all 6 requirements, and every `coverage` cell reads `GAP`.
- [x] The `RAID Log` has 9 entries.
- [x] The first push is done. `docs/ba/00-project-charter.md` and `docs/ba/01-BRD.md` render on github.com.
- [x] The Airtable CSVs are in `docs/ba/airtable/` and `data/raw/plans_raw.csv` is in the repo.
- [x] `git status` shows a clean tree, and `.env` and any `.pbix` file are not tracked.
- [x] `data/raw/` contains the Census CSV, both FCC files (or a README that points to them), and `plans_raw.csv`.
- [x] DS-01 to DS-05 are logged.
- [x] A search of the repo for the first 8 characters of your key finds nothing. In Visual Studio: **Edit** > **Find and Replace** > **Find in Files**.

---

# Field list (copy for your notes)

- **Requirements**: req_id (primary), title, type, description, priority, status, linked stories (link), linked tests (link), test count (rollup), coverage (formula)
- **User Stories**: story_id (primary), as_a, i_want, so_that, acceptance_criteria, requirement (link)
- **Data Sources**: ds_id (primary), name, publisher, URL, version or as-of date, access date, license or terms, raw file name, origin, dictionary entries (link)
- **Data Dictionary**: table.column (primary), table, column, data type, description, origin, source (link), rules, example
- **Test Cases**: tc_id (primary), title, type, requirement (link), steps, expected, actual, result, run date, evidence, defects (link)
- **Defects**: def_id (primary), title, severity, test case (link), status, found date, fixed date
- **RAID Log**: id (primary), type, description, impact, mitigation, status
