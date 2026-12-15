# Power BI build guide (about 45 to 60 minutes)

You need **Power BI Desktop** (free, Windows): https://powerbi.microsoft.com/desktop

The data model and numbers are already prepared. The steps below build a two-page dashboard that uses the same colours as the Python charts:
**risk / above average = `#C8553D`**, **safer / below average = `#5B7C99`**, **medium band = `#C9A227`**.

## 1. Load the data
1. Open Power BI Desktop > **Get data > Text/CSV** > choose `powerbi/scored_loans.csv` > **Transform Data**.
2. In Power Query check the types: `amount`, `duration`, `is_default`, `red_flags` = Whole number; `predicted_pd` = Decimal number; everything else = Text. Click **Close & Apply**.
3. Rename the query to `scored_loans` (the DAX in `measures.dax` assumes this name).
4. **Fairness step:** in Report view, hide `personal_status_sex`, `foreign_worker` and `age` (right-click > Hide in report view). They were deliberately not used in the model and should not appear as slicers or visuals.

## 2. Add the measures
Create every measure and the one calculated column from `measures.dax` (Modeling > New measure / New column). Format `Default Rate`, `Exposure Default Rate`, `Avg Predicted PD`, `Portfolio Default Rate`, `High Risk Share of Exposure` as **Percentage, 1 decimal**. Format `Total Exposure` and `Avg Loan` as **Whole number with thousands separator**. Then set `risk_band` to **Sort by column > risk_band_order**.

## 3. Page 1: "Portfolio overview"
| Visual | Fields | Notes |
|---|---|---|
| 4 Card visuals | `Loans`, `Total Exposure`, `Default Rate`, `Avg Predicted PD` | Row across the top |
| Clustered bar | Axis `status`, Values `Default Rate` | Title: "Overdrawn checking accounts default most" |
| Clustered bar | Axis `purpose`, Values `Default Rate` | Sort descending; title it after what you see |
| Clustered column | Axis `duration_band`, Values `Default Rate` | Title: "Longer loans default more" |
| Slicers | `risk_band`, `housing`, `job` | Keep to 3 |

Colour the bars with **conditional formatting > Field value** based on `Default Rate vs Portfolio`: above 0 = `#C8553D`, below 0 = `#5B7C99`. Add a constant line at the portfolio average (Analytics pane > Constant line, or use the `Portfolio Default Rate` measure).

## 4. Page 2: "Risk bands and drivers"
| Visual | Fields | Notes |
|---|---|---|
| Clustered column | Axis `risk_band`, Values `Default Rate` | Shows 9% / 29% / 54% rising bands |
| Table | `risk_band`, `Loans`, `Total Exposure`, `Default Rate`, `Avg Predicted PD` | Check it agrees with the notebook |
| Column | Axis `red_flags`, Values `Default Rate` | Shows default rising with red flags |
| Matrix | Rows `status`, Columns `duration_band`, Values `Default Rate` | Turn on background-colour conditional formatting (white to `#C8553D`) |
| Card | `High Risk Share of Exposure` | Money sitting in the High band |

## 5. Check your numbers (they must match)
With no slicers selected, you should see: **1,000 loans**, **3,271,258 DM exposure**, **30.0% default rate**. Risk bands: **Low 9.2% (349 loans), Medium 29.3% (338), High 54.0% (313)**. If a number differs, a data type or measure is wrong.

## 6. Finish and share
1. Use clear page titles and a title on every visual that states the finding.
2. **File > Export > PDF**, and take a full-page screenshot of each page.
3. Save screenshots to `powerbi/` (e.g. `dashboard_page1.png`) and the `.pbix` to the same folder, then upload to GitHub. (`.pbix` files can be large; the CSV is small, so this is fine.)
4. Publishing a live link requires a work or school Power BI account; screenshots plus the `.pbix` are enough for a portfolio.
5. Only after this is done, add Power BI to your resume.
