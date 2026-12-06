# Data Dictionary — Synthetic FY2025 IT Expenditure

## Grain and time coverage

One row represents one month, region, business area, IT area and cost-element group. The expected count is 12 months × 4 regions × 4 business areas × 5 IT areas × 5 cost-element groups = **4,800 clean rows**.

- Plan is populated for all 12 months.
- Actual is populated for January–September with six historical blanks intentionally retained for QA training.
- Forecast is populated for October–December; Actual blanks in these future months are expected.
- All data and scenario notes are fictional.

## Fields

| Field | Suggested type | Definition | Notes |
|---|---|---|---|
| RecordID | Whole number | Row identifier | Not the analytical grain key. |
| MonthStart | Date | First day of the month | Join to the date dimension using the monthly fact grain. |
| FiscalYear | Whole number | Fiscal year | 2025 in this dataset. |
| Region | Text | Geographic region | North America, Europe, APAC, LATAM. |
| BusinessArea | Text | Business function | Corporate, Sales, Operations, Finance. |
| ITArea | Text | IT capability | Infrastructure, Business Applications, Data & Analytics, Cybersecurity, Workplace Technology. |
| CostElementGroup | Text | Spend classification | Internal Labor, Shared Services, Software & Licenses, Cloud & Infrastructure, Professional Services. |
| CostCenter | Text | Synthetic cost-center identifier | Derived from Region, BusinessArea and ITArea. |
| PlanAmount | Decimal / currency | Budgeted monthly spend | Populated for all 12 months. |
| ActualAmount | Decimal / currency / blank | Recorded actual spend | Jan–Sep, six historical blanks intentionally retained; Oct–Dec blank by design. |
| ForecastAmount | Decimal / currency / blank | Forecast spend | Oct–Dec only. |
| CostDriverMetric | Text | Name of operational driver | Cost index vs plan, vendor rate index, labor hours index, active license utilization, cloud consumption index. |
| CostDriverIndex | Decimal | Driver observation/index | Non-additive. Compare only within a consistent metric and unit. |
| CostDriverUnit | Text | Driver definition | Index, hours vs plan, share of purchased seats, consumption vs plan. |
| ScenarioNote | Text | Synthetic scenario context | Training field; not a standard finance-source field. |

## Key definitions

- **Variance** = Actual − Plan. Positive = overspend; negative = underspend.
- **Variance %** = (Actual − Plan) / Plan.
- **Budget utilization** = Actual / Plan.
- **Remaining-period forecast variance** = Oct–Dec Forecast − Oct–Dec Plan.
- **Latest Estimate** = Jan–Sep Actual + Oct–Dec Forecast.
- **Latest Estimate variance** = Full-year Latest Estimate − Full-year Plan.

Never compare nine months of Actual to twelve months of Plan. Use aligned periods. Never sum `CostDriverIndex`; it is a ratio/index field.
