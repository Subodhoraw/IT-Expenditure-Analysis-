# Power BI Dashboard Build Guide

## Model used in the completed report

Fact table: `FactITExpenditure`.

Dimensions:
- `DimDate` — one row per date; includes Date, Year, MonthNumber, MonthName, MonthShort, Quarter and MonthStart.
- `DimCostCenter` — unique CostCenter with Region, BusinessArea and ITArea.
- `DimCostElement` — unique CostElementGroup.
- `KPI Selector` — disconnected selector table for the dynamic KPI card; do not relate it to fact/dimension tables.

Relationships (one-to-many, single direction from dimension to fact):
- `DimDate[Date]` (1) → `FactITExpenditure[MonthStart]` (*).
- `DimCostCenter[CostCenter]` (1) → `FactITExpenditure[CostCenter]` (*).
- `DimCostElement[CostElementGroup]` (1) → `FactITExpenditure[CostElementGroup]` (*).

Ensure the dimension-side keys are unique and nonblank. Mark `DimDate` as the date table. Sort `DimDate[MonthShort]` by `DimDate[MonthNumber]`.

## Report pages

### Executive Overview
- KPI cards: YTD Actual, YTD Plan, YTD Variance, YTD Budget Utilization.
- Slicers: Region, BusinessArea, ITArea, CostElementGroup.
- Monthly Actual vs Plan trend.
- YTD Budget Variance by Region.
- YTD Actual vs Plan by Cost Element.
- YTD Budget Variance by Cost Element.
- Management Root-Cause Investigation table.
- Data-quality footnote for six missing historical Actual values.

### Root Cause Analysis
Use decomposition tree and detailed table to navigate Region → BusinessArea → ITArea → CostElementGroup → CostCenter. Driver filters must be aligned between cards, table, chart and decomposition tree when presenting a driver-specific result.

Dedicated case scopes:
- Europe Shared Services, May–Sep: Vendor rate index.
- APAC Infrastructure Internal Labor, Jul–Sep: Labor hours index.
- North America Business Applications Software & Licenses, Apr–Sep: Active license utilization.
- LATAM Infrastructure Cloud & Infrastructure, Aug–Sep: Cloud consumption index.

### DAX Financial Validation
Cards or a table for base totals, matched-period YTD, annual plan, remaining-period forecast and full-year Latest Estimate. Use `docs/financial_validation.md` as the acceptance criteria.

## Important DAX/report design rules

- Compare Actual and Plan over exactly the same dates.
- YTD measures use the latest available Actual month and remove the date dimension filter before applying the YTD window. Other dimensional filters remain active.
- The date slicer can be ignored by a YTD measure that calls `REMOVEFILTERS(DimDate)`; communicate this to report users.
- `CostDriverIndex` is not additive. Filter by a single `CostDriverMetric` or use the corresponding driver-specific measure.
- Keep driver-specific filters at page level on dedicated root-cause pages when cards and all visuals should share the same scope. Use visual-level filters only when intentionally isolating one visual.
- The current dataset has no overlapping Actual/Forecast months; forecast accuracy is therefore blank by design.
- The current dataset has no 2024 Actuals; YoY/Previous YTD is blank by design.

## Visual validation

1. Test one Region, one BusinessArea, one ITArea and one CostElementGroup individually and in combination.
2. Confirm executive KPI cards reconcile to the validation page when all slicers are cleared.
3. Confirm table totals match cards when both share the same filters.
4. Confirm driver-specific page filters align across cards, decomposition trees, tables and charts.
5. Confirm months sort chronologically.
6. Confirm Oct–Dec Actual remains blank and Forecast is used for full-year outlook.
7. Retain the six-record historical Actual caveat.
