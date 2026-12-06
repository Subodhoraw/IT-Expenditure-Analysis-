from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
raw_path = ROOT / "data" / "it_expenditure_raw.csv"
out_path = ROOT / "data" / "it_expenditure_clean.csv"

df = pd.read_csv(raw_path)

# Standardize text values before duplicate detection.
text_cols = ["Region", "BusinessArea", "ITArea", "CostElementGroup",
             "CostCenter", "CostDriverMetric", "CostDriverUnit", "ScenarioNote"]
for col in text_cols:
    df[col] = df[col].astype("string").str.strip()

# Convert dates and numbers safely.
df["MonthStart"] = pd.to_datetime(df["MonthStart"], errors="coerce")
for col in ["PlanAmount", "ActualAmount", "ForecastAmount", "CostDriverIndex"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Flag bad dates and missing plan separately; don't silently fabricate values.
invalid_dates = int(df["MonthStart"].isna().sum())
missing_plan = int(df["PlanAmount"].isna().sum())

# The analytical grain is MonthStart x Region x BusinessArea x ITArea x CostElementGroup.
grain = ["MonthStart", "Region", "BusinessArea", "ITArea", "CostElementGroup"]
duplicate_count = int(df.duplicated(subset=grain, keep="first").sum())
df = df.sort_values("RecordID").drop_duplicates(subset=grain, keep="first")

# Preserve blank historical Actuals for investigation; blanks are not automatically zero.
df["MonthStart"] = df["MonthStart"].dt.strftime("%Y-%m-%d")
df.to_csv(out_path, index=False)

print(f"Raw rows after import: {len(pd.read_csv(raw_path)):,}")
print(f"Duplicate business keys removed: {duplicate_count:,}")
print(f"Invalid dates: {invalid_dates:,}")
print(f"Missing plan values: {missing_plan:,}")
print(f"Clean rows: {len(df):,}")
print(f"Clean dataset saved to: {out_path}")
