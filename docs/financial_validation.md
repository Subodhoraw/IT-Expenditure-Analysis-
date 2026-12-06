# Financial Validation — Synthetic FY2025

## 1. Company-level reconciliation

| Check | Expected result |
|---|---:|
| YTD Actual (Jan–Sep) | $53,763,295.19 |
| YTD Plan (Jan–Sep) | $53,157,856.61 |
| YTD Variance | +$605,438.58 |
| YTD Variance % | +1.14% |
| YTD Budget Utilization | 101.14% |
| Full-year Plan | $71,979,777.96 |
| Remaining-period Forecast (Oct–Dec) | $19,505,872.08 |
| Remaining-period Plan (Oct–Dec) | $18,821,921.35 |
| Remaining Forecast vs Plan | +$683,950.73 (+3.63%) |
| Full-year Latest Estimate | $73,269,167.27 |
| Latest Estimate vs Plan | +$1,289,389.31 (+1.79%) |

Reconciliation identities:

```text
YTD Variance = YTD Actual - YTD Plan
             = 53,763,295.19 - 53,157,856.61
             = 605,438.58

Remaining-period variance = Oct-Dec Forecast - Oct-Dec Plan
                           = 19,505,872.08 - 18,821,921.35
                           = 683,950.73

Full-year Latest Estimate = YTD Actual + Oct-Dec Forecast
                          = 53,763,295.19 + 19,505,872.08
                          = 73,269,167.27

Latest Estimate variance = Full-year Latest Estimate - Full-year Plan
                         = 73,269,167.27 - 71,979,777.96
                         = 1,289,389.31
```

## 2. Data-quality checks

- Raw rows: **4,803**.
- Clean rows: **4,800**.
- Duplicate business-grain rows removed: **3**.
- Trailing-space defects in Region: **3**.
- Missing ActualAmount values in Jan–Sep historical period: **6**.
- Blank ActualAmount in Oct–Dec future period: **1,200** (expected; the periods are forecast-only).
- Oct–Dec ForecastAmount populated: **1,200**.

Do not automatically replace the six historical Actual blanks with zero. The YTD Actual and variance currently sum available Actual values only and remain provisional.

## 3. Driver-specific investigation checks

| Case | Period | Actual | Plan | Variance | Variance % | Average driver index |
|---|---|---:|---:|---:|---:|---:|
| Europe Shared Services — Vendor rate | May–Sep | $1,992,598.61 | $1,585,930.53 | +$406,668.08 | +25.64% | 1.25284 |
| APAC Infrastructure — Labor hours | Jul–Sep | $486,815.03 | $410,196.06 | +$76,618.97 | +18.68% | 1.17258 |
| North America Business Applications — License utilization | Apr–Sep | $328,854.75 | $455,830.47 | −$126,975.72 | −27.86% | 0.63125 |
| LATAM Infrastructure — Cloud consumption | Aug–Sep | $194,283.21 | $146,285.04 | +$47,998.17 | +32.81% | 1.32862 |

These are driver-specific records and are not interchangeable with broader page-level region/category totals.

## 4. Model and visual checks

Before publishing, verify:

- `DimDate[Date]` is unique, contiguous and marked as the Date table.
- `DimDate[Date]` (1) relates to `FactITExpenditure[MonthStart]` (*).
- `DimCostCenter[CostCenter]` (1) relates to `FactITExpenditure[CostCenter]` (*).
- `DimCostElement[CostElementGroup]` (1) relates to `FactITExpenditure[CostElementGroup]` (*).
- Relationships are active and use single-direction filtering from dimensions to fact.
- `MonthShort` is sorted by `MonthNumber`.
- Currency and percentage measures use proper formats (do not multiply percentages by 100 in DAX).
- Actual and Plan comparisons use matching date ranges.
- Future Actuals remain blank; Forecast is used for Oct–Dec.
- Driver-specific filter context is aligned between cards, tables, decomposition trees and charts on each investigation page.
- Six missing historical Actual values remain visible as a qualification.

## 5. Measures expected to return blank

- **YoY / Previous YTD:** this practice dataset contains 2025 only, not 2024 Actuals.
- **Forecast WAPE / Forecast Accuracy:** there are no overlapping periods with both ActualAmount and ForecastAmount populated. Historical forecast snapshots are required.

A blank result is expected and should not be replaced with a fabricated number.
