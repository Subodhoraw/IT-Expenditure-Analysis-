"""Run reproducible data-quality and financial reconciliation checks."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
raw = pd.read_csv(ROOT / "data" / "it_expenditure_raw.csv")
df = pd.read_csv(ROOT / "data" / "it_expenditure_clean.csv", parse_dates=["MonthStart"])

GRAIN = ["MonthStart", "Region", "BusinessArea", "ITArea", "CostElementGroup"]
assert len(raw) == 4_803, f"Expected 4,803 raw rows; found {len(raw)}"
assert len(df) == 4_800, f"Expected 4,800 clean rows; found {len(df)}"
assert not df.duplicated(GRAIN).any(), "Duplicate business-grain rows remain in clean data"
assert df["CostCenter"].notna().all(), "CostCenter has blank keys"

historical = df[df["MonthStart"].dt.month <= 9]
future = df[df["MonthStart"].dt.month >= 10]
missing_historical_actual = int(historical["ActualAmount"].isna().sum())
future_actual_blanks = int(future["ActualAmount"].isna().sum())
future_forecast_populated = int(future["ForecastAmount"].notna().sum())
assert missing_historical_actual == 6, f"Expected 6 missing historical Actuals; found {missing_historical_actual}"
assert future_actual_blanks == 1_200, f"Expected 1,200 future Actual blanks; found {future_actual_blanks}"
assert future_forecast_populated == 1_200, f"Expected 1,200 future Forecast values; found {future_forecast_populated}"

plan_ytd = float(historical["PlanAmount"].sum())
actual_ytd = float(historical["ActualAmount"].sum())
plan_fy = float(df["PlanAmount"].sum())
forecast_future = float(future["ForecastAmount"].sum())
latest_estimate = actual_ytd + forecast_future

checks = {
    "YTD Plan": (plan_ytd, 53_157_856.61),
    "YTD Actual (nonblank values)": (actual_ytd, 53_763_295.19),
    "Full-year Plan": (plan_fy, 71_979_777.96),
    "Remaining-period Forecast": (forecast_future, 19_505_872.08),
    "Full-year Latest Estimate": (latest_estimate, 73_269_167.27),
}
for label, (actual, expected) in checks.items():
    assert abs(actual - expected) < 0.02, f"{label} mismatch: {actual:,.2f} != {expected:,.2f}"

print("PASS — raw rows:", f"{len(raw):,}")
print("PASS — clean rows:", f"{len(df):,}")
print("PASS — unique analytical grain")
print("PASS — historical missing Actuals:", missing_historical_actual)
print("PASS — expected Oct-Dec Actual blanks:", future_actual_blanks)
print("PASS — Oct-Dec Forecast values:", future_forecast_populated)
for label, (actual, _) in checks.items():
    print(f"PASS — {label}: ${actual:,.2f}")
print("NOTE — six missing historical Actual values remain unresolved; results are provisional.")
