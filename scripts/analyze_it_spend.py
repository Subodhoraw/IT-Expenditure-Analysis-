from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
data_path = ROOT / "data" / "it_expenditure_clean.csv"
out_dir = ROOT / "outputs"
out_dir.mkdir(exist_ok=True)

df = pd.read_csv(data_path, parse_dates=["MonthStart"])
for col in ["PlanAmount", "ActualAmount", "ForecastAmount", "CostDriverIndex"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["Variance"] = df["ActualAmount"] - df["PlanAmount"]
df["ForecastVariance"] = df["ForecastAmount"] - df["PlanAmount"]
df["VariancePct"] = df["Variance"] / df["PlanAmount"].replace(0, pd.NA)

historical = df[df["MonthStart"].dt.month <= 9].copy()
future = df[df["MonthStart"].dt.month >= 10].copy()

plan_ytd = historical["PlanAmount"].sum()
actual_ytd = historical["ActualAmount"].sum(min_count=1)
plan_future = future["PlanAmount"].sum()
forecast_future = future["ForecastAmount"].sum()
plan_fy = df["PlanAmount"].sum()
latest_estimate = actual_ytd + forecast_future

print("YTD Plan:", round(plan_ytd, 2))
print("YTD Actual (blank actuals excluded):", round(actual_ytd, 2))
print("YTD variance:", round(actual_ytd - plan_ytd, 2))
print("YTD variance %:", round((actual_ytd / plan_ytd - 1) * 100, 2))
print("Remaining-period forecast vs plan:", round(forecast_future - plan_future, 2))
print("Full-year latest estimate:", round(latest_estimate, 2))
print("Full-year latest estimate vs plan %:", round((latest_estimate / plan_fy - 1) * 100, 2))
print("Historical blank actual rows:", int(historical["ActualAmount"].isna().sum()))

monthly = (
    df.groupby("MonthStart", as_index=False)
      .agg(Plan=("PlanAmount", "sum"),
           Actual=("ActualAmount", lambda s: s.sum(min_count=1)),
           Forecast=("ForecastAmount", lambda s: s.sum(min_count=1)))
)
monthly["LatestEstimate"] = monthly["Actual"].fillna(0) + monthly["Forecast"].fillna(0)
monthly.to_csv(out_dir / "monthly_summary.csv", index=False)

# Seeded investigation segments. In a real project, discover these with variance ranking,
# then validate driver evidence and source-system records.
checks = [
    ("Europe | Shared Services | May-Sep",
     (df.Region.eq("Europe") & df.CostElementGroup.eq("Shared Services") &
      df.MonthStart.dt.month.between(5, 9))),
    ("APAC | Infrastructure | Internal Labor | Jul-Sep",
     (df.Region.eq("APAC") & df.ITArea.eq("Infrastructure") &
      df.CostElementGroup.eq("Internal Labor") & df.MonthStart.dt.month.between(7, 9))),
    ("North America | Business Applications | Software & Licenses | Apr-Sep",
     (df.Region.eq("North America") & df.ITArea.eq("Business Applications") &
      df.CostElementGroup.eq("Software & Licenses") & df.MonthStart.dt.month.between(4, 9))),
    ("LATAM | Infrastructure | Cloud & Infrastructure | Aug-Sep",
     (df.Region.eq("LATAM") & df.ITArea.eq("Infrastructure") &
      df.CostElementGroup.eq("Cloud & Infrastructure") & df.MonthStart.dt.month.between(8, 9))),
]
results = []
for label, mask in checks:
    x = df.loc[mask]
    p, a = x["PlanAmount"].sum(), x["ActualAmount"].sum(min_count=1)
    results.append({"Segment": label, "Plan": p, "Actual": a,
                    "Variance": a-p, "VariancePct": (a-p)/p if p else None,
                    "DriverMetric": ", ".join(sorted(x["CostDriverMetric"].dropna().unique())),
                    "AverageCostDriverIndex": x["CostDriverIndex"].mean(),
                    "ObservedRowsWithActual": int(x["ActualAmount"].notna().sum())})
findings = pd.DataFrame(results)
findings.to_csv(out_dir / "root_cause_summary.csv", index=False)

# Region-level YTD reconciliation for the Executive Overview.
regional = (
    historical.groupby("Region", as_index=False)
    .agg(Plan=("PlanAmount", "sum"),
         Actual=("ActualAmount", lambda s: s.sum(min_count=1)))
)
regional["Variance"] = regional["Actual"] - regional["Plan"]
regional["VariancePct"] = regional["Variance"] / regional["Plan"].replace(0, pd.NA)
regional.to_csv(out_dir / "regional_ytd_summary.csv", index=False)

print("\nSegment findings")
print(findings.to_string(index=False))

# Simple trend plot. Actual is populated Jan-Sep and Forecast Oct-Dec.
fig, ax = plt.subplots(figsize=(11, 5))
ax.plot(monthly["MonthStart"], monthly["Plan"], marker="o", label="Plan")
ax.plot(monthly["MonthStart"], monthly["Actual"], marker="o", label="Actual")
ax.plot(monthly["MonthStart"], monthly["Forecast"], marker="o", label="Forecast")
ax.set_title("IT Expenditure: Monthly Plan, Actual and Remaining Forecast")
ax.set_ylabel("Spend")
ax.grid(True, alpha=.3)
ax.legend()
fig.tight_layout()
fig.savefig(out_dir / "monthly_spend_trend.png", dpi=160)
print(f"\nOutputs saved to {out_dir}")
