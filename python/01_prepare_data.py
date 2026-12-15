"""Step 1: clean the raw UCI Statlog German Credit data, add analysis fields,
write a clean CSV and load it into a SQLite database.

Run from the project root:  python python/01_prepare_data.py
"""
import sqlite3
import pandas as pd

raw = pd.read_csv("data/german_credit_raw.csv")
df = raw.copy()

# --- Target: the source column credit_risk is 1 = good, 0 = bad. We want default = 1.
df["is_default"] = (df["credit_risk"] == 0).astype(int)
df = df.drop(columns="credit_risk")

# --- Readable labels
df["status"] = df["status"].map({
    "... < 100 DM": "1. < 0 DM",   # label corrected to UCI documentation (see README, Data quality)
    "0 <= ... < 200 DM": "2. 0-200 DM",
    "... >= 200 DM / salary for at least 1 year": "3. >= 200 DM",
    "no checking account": "4. No checking account",
})
df["savings"] = df["savings"].map({
    "... < 100 DM": "1. < 100 DM", "100 <= ... < 500 DM": "2. 100-500 DM",
    "500 <= ... < 1000 DM": "3. 500-1000 DM", "... >= 1000 DM": "4. >= 1000 DM",
    "unknown/no savings account": "5. Unknown / none",
})
df["employment_duration"] = df["employment_duration"].map({
    "unemployed": "1. Unemployed", "... < 1 year": "2. < 1 year",
    "1 <= ... < 4 years": "3. 1-4 years", "4 <= ... < 7 years": "4. 4-7 years",
    "... >= 7 years": "5. >= 7 years",
})
df["credit_history"] = df["credit_history"].map({
    "no credits taken/all credits paid back duly": "No credits / all repaid",
    "all credits at this bank paid back duly": "All repaid at this bank",
    "existing credits paid back duly till now": "Existing credits repaid so far",
    "delay in paying off in the past": "Past delays",
    "critical account/other credits existing": "Critical / other credits elsewhere",
})
df["job"] = df["job"].map({
    "unemployed/unskilled - non-resident": "Unskilled non-resident",
    "unskilled - resident": "Unskilled resident",
    "skilled employee/official": "Skilled employee",
    "management/self-employed/highly qualified employee/officer": "Management / highly skilled",
})

# --- Purpose labels: the source CSV's labels are shifted relative to the UCI documentation.
# Evidence: category sizes (234, 103, 181, 280, 12, 22, 50, 9, 97, 12) and default counts only
# match the UCI frequency table with this mapping. Raw file is left untouched (see README, Data quality).
df["purpose"] = df["purpose"].map({
    "car (new)": "Car (new)",
    "car (used)": "Car (used)",
    "radio/television": "Furniture / equipment",   # 181 loans
    "domestic appliances": "Radio / television",    # 280 loans
    "repairs": "Domestic appliances",               # 12 loans
    "education": "Repairs",                         # 22 loans
    "retraining": "Education",                      # 50 loans
    "business": "Retraining",                       # 9 loans
    "others": "Business",                           # 97 loans
    "furniture/equipment": "Others",                # 12 loans
})
assert df["purpose"].notna().all()

df["property"] = df["property"].map({
    "real estate": "Real estate", "building society savings agreement/life insurance": "Savings agreement / insurance",
    "car or other": "Car or other", "unknown/no property": "Unknown / none",
})

# --- Derived bands (sortable prefixes so charts and SQL order correctly)
df["amount_band"] = pd.cut(df["amount"], [0, 1500, 3000, 6000, 1e9],
    labels=["1. < 1,500", "2. 1,500-3,000", "3. 3,000-6,000", "4. > 6,000"]).astype(str)
df["duration_band"] = pd.cut(df["duration"], [0, 12, 24, 36, 1e9],
    labels=["1. <= 12 months", "2. 13-24 months", "3. 25-36 months", "4. > 36 months"]).astype(str)
df["age_band"] = pd.cut(df["age"], [0, 24, 34, 44, 54, 200],
    labels=["1. < 25", "2. 25-34", "3. 35-44", "4. 45-54", "5. 55+"]).astype(str)
df.insert(0, "loan_id", [f"L{i:04d}" for i in range(1, len(df) + 1)])

# --- Quality checks
assert df.isna().sum().sum() == 0, "unexpected missing values"
assert df["loan_id"].is_unique
assert set(df["is_default"]) == {0, 1}
print("rows:", len(df), "| default rate:", round(df["is_default"].mean() * 100, 1), "%")

df.to_csv("data/credit_clean.csv", index=False)

con = sqlite3.connect("data/credit_risk.db")
df.to_sql("loans", con, if_exists="replace", index=False)
con.execute("CREATE INDEX IF NOT EXISTS idx_loans_default ON loans(is_default)")
con.commit()
print("loaded table loans:", con.execute("SELECT COUNT(*) FROM loans").fetchone()[0], "rows")
