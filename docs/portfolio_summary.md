# Portfolio Summary — IT Expenditure Analysis

## One-line project summary

Built a Power BI financial analytics solution using synthetic FY2025 data to monitor IT expenditure against plan, model year-end outlook, and investigate four seeded cost-driver patterns across regions and technology cost categories.

## Resume/portfolio bullets (edit to reflect your exact contribution)

- Cleaned and validated a 4,803-row raw financial dataset into 4,800 analysis-ready records using Power Query/Python, resolving three duplicate business-grain rows and three Region whitespace defects while preserving six missing historical Actuals for QA.
- Designed a star-schema Power BI model with a monthly fact table, Date, Cost Center and Cost Element dimensions, and single-direction one-to-many relationships.
- Developed DAX measures for matched-period YTD Actual/Plan, variance, budget utilization, month-over-month analysis, rolling three-month spend, full-year Latest Estimate, remaining budget and a disconnected dynamic KPI selector.
- Built an Executive Overview and root-cause investigation report with KPI cards, slicers, monthly trend, regional/cost-element variance, decomposition tree and driver-specific analysis.
- Investigated four synthetic scenarios: Europe vendor-rate pressure (+$406.7K), APAC labor-hour growth (+$76.6K), North America license underspend (−$127.0K) and LATAM cloud-consumption overspend (+$48.0K).

## Interview explanation structure

1. **Business problem:** make IT spend and budget variance transparent across regions and cost elements.
2. **Data preparation:** clean text, enforce types, remove duplicate grain keys, assess missingness.
3. **Data model:** fact table plus date, cost center and cost element dimensions.
4. **DAX:** matched-period calculations, time intelligence, iterators, filter context and dynamic KPIs.
5. **Analysis:** regional/cost-element variance and four driver-led investigations.
6. **Recommendation:** vendor contract review, labor planning, license reclamation and cloud optimization.
7. **Limitations:** synthetic data; six historical Actuals missing; no prior-year Actuals or overlapping forecast actuals.
