# DAX Reference and Design Notes

This document explains the DAX patterns used in the Power BI report. The copy-ready measures are in [`../dax/measures.dax`](../dax/measures.dax). Create each measure separately in Power BI Desktop; do not paste the entire `.dax` file into a single measure editor.

## Core financial logic

- `TotalActual` and `TotalPlan` are additive sums from the fact table.
- `TotalVariance = TotalActual - TotalPlan`; positive values mean overspend, negative values mean underspend.
- `Budget Utilization % = TotalActual / TotalPlan`.
- `YTD Actual` and `YTD Plan` use the same cutoff date so the comparison is period-aligned.

## Filter context and iterators

- `CALCULATE` evaluates an expression under a modified filter context.
- `FILTER` iterates a table and retains rows meeting a condition.
- `VALUES` returns distinct values visible in the current filter context.
- `SUMX` and `AVERAGEX` iterate a table and evaluate an expression for each row.
- A measure reference inside an iterator performs implicit context transition; explicit `CALCULATE` is useful when the expression is a raw aggregation or when you want to make the transition explicit.
- `REMOVEFILTERS(DimDate)` clears date-dimension filters while preserving filters from other dimensions.

## Time intelligence

- `DATEADD` shifts the current date set, used for previous-month comparison.
- `SAMEPERIODLASTYEAR` shifts the current date selection back one year.
- `DATESBETWEEN` creates the aligned date window for YTD and previous YTD.
- `DATESINPERIOD` is useful for rolling periods; the supplied measure uses `EOMONTH` and `DATESBETWEEN` to define a clear three-complete-month window.

The date table should be a contiguous daily calendar, marked as the model Date table, and related to the monthly fact table using `DimDate[Date]` to `FactITExpenditure[MonthStart]`. The report's `MonthShort` must be sorted by `MonthNumber`.

## Forecasting

- `Remaining Annual Budget = Annual Plan - YTD Actual`.
- `Forecast Year-End Spend = YTD Actual + Remaining Period Forecast`.
- `Year-End Forecast Variance = Forecast Year-End Spend - Annual Plan`.
- Forecast WAPE requires periods with both Actual and Forecast values. This dataset has non-overlapping Actual (Jan–Sep) and Forecast (Oct–Dec), so WAPE and Forecast Accuracy correctly return blank.

## Dynamic KPI selector

`KPI Selector` is a disconnected table. A slicer selects one KPI name; `SELECTEDVALUE` reads that choice and `SWITCH` returns the corresponding measure. Do not create a relationship from `KPI Selector` to the fact or dimension tables. A dynamic format string distinguishes currency values from percentage values without multiplying values by 100.

## Driver-index measures

`CostDriverIndex` is a non-additive ratio/index. It should not be summed and unlike driver types should not be averaged together. Use one driver metric at a time:

- Vendor rate index
- Labor hours index
- Active license utilization
- Cloud consumption index

The dedicated measures in `dax/measures.dax` apply the corresponding `CostDriverMetric` filter. Keep the same driver scope across cards, tables, charts and decomposition trees when reporting a driver-specific investigation.

## Current dataset limitations

- It contains FY2025 only. YoY and Previous YTD return blank because no 2024 Actuals are available.
- Actual and Forecast periods do not overlap. Forecast accuracy returns blank.
- Six historical Actual values are missing; YTD amounts remain provisional until reconciled.
