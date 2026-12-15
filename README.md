# Credit Risk Analysis: SQL + Python + Power BI

An end-to-end analysis of **1,000 real loan applications**: which borrower and loan characteristics go with default, how well a simple explainable model can rank risk, and what a cost-based approval rule would save.

| Layer | What it does | Where |
|---|---|---|
| **SQL** | 10 segment-analysis queries (CTEs, window functions, conditional aggregation) | `sql/` |
| **Python** | Cleaning, exploratory charts, logistic-regression risk model, cost-based decision rule | `python/` |
| **Power BI** | Data model, DAX measures and build guide for a two-page dashboard | `powerbi/` |

## Data
**UCI Statlog (German Credit Data)**: 1,000 loans from a German bank, each labelled good or bad (30% bad). Amounts are in Deutsche Marks (DM).
Source: [UCI Machine Learning Repository](https://doi.org/10.24432/C5NC77), licensed CC BY 4.0.
Citation: Hofmann, H. (1994). *Statlog (German Credit Data)* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5NC77

This is a classic public benchmark, not data from any lender I worked for. It is old and German, so the findings describe this dataset, not today's Indian lending market.

## Headline results
- **Checking-account status is the strongest signal:** 49% default with an overdrawn account (< 0 DM) vs 12% with no checking account.
- **Longer and larger loans are riskier:** default rises from 21% (12 months or less) to 52% (over 36 months), and is 46% for loans above 6,000 DM.
- **Five easy red flags work as a scorecard:** default rises from 13% (no flags) to 55% (three flags). The SQL and Python versions give identical numbers.
- **The model ranks risk well:** hold-out AUC **0.79**, Gini **0.58**, KS **0.50** (5-fold CV AUC 0.78). A random forest benchmark scores the same, so the explainable model is enough.
- **Risk bands separate borrowers:** actual default is **9% (Low), 29% (Medium), 54% (High)**.
- **Cost-based rule:** with a 5:1 cost of approving a bad loan vs rejecting a good one (the ratio in the dataset documentation), rejecting applicants with predicted default of 17% or more cuts total cost by **63%** vs approving everyone, but it would reject about 62% of applicants. A real lender would price the middle band instead of rejecting it.

![Default rate by checking-account status](charts/01_default_by_checking_status.png)
![Default across risk bands](charts/10_default_by_risk_band.png)
![Strongest drivers of predicted default](charts/11_model_drivers.png)

More charts are in `charts/`; the full story is in `python/02_risk_analysis.ipynb`; SQL output is in `sql/results.md`.

## Data quality (two issues found and fixed)
The copy of the dataset I downloaded (`data/german_credit_raw.csv`, left untouched) had label problems. I checked every categorical column against the frequency table in the UCI documentation:
1. **Checking-account label:** the lowest bracket was printed as "< 100 DM". Group sizes (274 / 269 / 63 / 394 loans) match the UCI categories exactly, where that bracket is "< 0 DM". Relabelled.
2. **Loan-purpose labels were shifted:** for example the 280-loan group was labelled "domestic appliances", but 280 loans is the UCI size of *radio/television*. The category sizes only match the UCI table under one consistent mapping, so purposes were remapped (documented in `python/01_prepare_data.py`). Three tiny categories (9 to 12 loans each) are too small to interpret and are excluded from purpose charts by a minimum-size rule. The ten-category mapping is inferred from group sizes and default counts, so confirm against the UCI documentation before relying on any single small category.

All other categorical columns matched the UCI sizes exactly. No missing values.

## Fairness
Sex (`personal_status_sex`), nationality (`foreign_worker`) and `age` are **not used as model inputs**. They stay in the clean file for descriptive analysis only, and the Power BI guide hides them from the report.

## Reproduce
```bash
pip install -r requirements.txt
python python/01_prepare_data.py        # clean data, build data/credit_risk.db
python sql/run_queries.py               # run the 10 SQL queries, write sql/results.md
cd python && jupyter nbconvert --to notebook --execute --inplace 02_risk_analysis.ipynb
```
The notebook writes the charts to `charts/` and `data/scored_loans.csv` (loans plus predicted default probability and risk band). Everything is seeded (42), so results repeat exactly.

## Power BI
`powerbi/` contains the scored data, the DAX measures (`measures.dax`) and a step-by-step `BUILD_GUIDE.md`, including the numbers the finished dashboard must show so it can be checked. *Dashboard screenshots will be added to this folder once built.*

## Limitations
- Small, old sample from one German bank.
- The 5:1 cost ratio comes from the dataset documentation; a real lender would use its own margins and loss rates.
- Predicted probabilities are slightly over-confident in the High band (average predicted 60% vs 54% actual); a production model would be recalibrated.
- Associations are not causes: for example, applicants with credit elsewhere default *less*, probably because other lenders had already screened them.

## Skills demonstrated
SQL (joins, aggregation, CTEs, window functions, conditional aggregation) · Python (pandas, scikit-learn, matplotlib) · data validation against documentation · logistic regression, cross-validation, AUC / Gini / KS · cost-sensitive decision rules · responsible use of sensitive attributes · Power BI / DAX (build pack)

*Author: Anant Vishwakarma*
