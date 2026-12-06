# IT Expenditure Analysis | Power BI Portfolio Project

> **Training-project disclaimer:** This is a fully synthetic FY2025 case study created for portfolio and learning purposes. All financial values, regions, cost centers, operational drivers and root-cause patterns are fictional. They are not real company data and do not represent Optum or any employer.

![Power BI](https://img.shields.io/badge/Power%20BI-DAX%20%7C%20Power%20Query-F2C811?logo=powerbi&logoColor=black)
![Python](https://img.shields.io/badge/Python-pandas%20%7C%20Matplotlib-3776AB?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Project-Portfolio%20Case%20Study-2563eb)

## Executive overview

This project analyses IT expenditure against budget and forecast across regions, business areas, IT areas and cost-element groups. It demonstrates data cleaning, dimensional modelling, DAX time intelligence, financial forecasting, Power BI dashboard design and evidence-led root-cause investigation.

The executive report is designed to answer:

1. How much has the organisation spent against plan so far?
2. Which regions and cost categories contribute most to budget variance?
3. Which operational drivers appear alongside overspending or underspending?
4. What is the expected full-year expenditure based on actuals plus the remaining-period forecast?

### Executive KPI snapshot

| Measure | Synthetic FY2025 result |
|---|---:|
| YTD Actual (Jan–Sep) | **$53,763,295.19** |
| YTD Plan (Jan–Sep) | **$53,157,856.61** |
| YTD Variance | **+$605,438.58** |
| YTD Variance % | **+1.14%** |
| YTD Budget Utilization | **101.14%** |
| Full-year Plan | **$71,979,777.96** |
| Remaining-period Forecast (Oct–Dec) | **$19,505,872.08** |
| Full-year Latest Estimate | **$73,269,167.27** |
| Latest Estimate vs Full-year Plan | **+$1,289,389.31 (+1.79%)** |

The YTD Actual total excludes six blank historical Actual values. Treat financial results as provisional until those records are reconciled.

## Power BI report preview

![Executive Overview dashboard](images/executive-overview.png)

The report contains an Executive Overview, cost-element analysis, financial validation and focused root-cause investigation pages. The screenshots below are examples captured from Power BI Desktop during the build.

### Root-cause investigation previews

| Europe — Shared Services | APAC — Infrastructure Labor |
|---|---|
| ![Europe Shared Services](images/root-cause-europe-shared-services.png) | ![APAC Infrastructure Labor](images/root-cause-apac-infrastructure.png) |
| North America — Software & Licenses | LATAM — Cloud & Infrastructure |
| ![North America Software](images/root-cause-north-america-software.png) | ![LATAM Cloud](images/root-cause-latam-cloud.png) |

## Dataset design

- **Clean dataset:** 4,800 rows.
- **Raw dataset:** 4,803 rows, including three duplicate business-grain rows.
- **Grain:** one row per `MonthStart × Region × BusinessArea × ITArea × CostElementGroup`.
- **Period:** FY2025.
- **Actual:** January–September 2025; six historical Actual values are intentionally blank for data-quality practice.
- **Forecast:** October–December 2025; blank Actuals in these future months are expected.
- **Plan:** all twelve months.
- **Dimensions:** four regions, four business areas, five IT areas and five cost-element groups.

See [`docs/data_dictionary.md`](docs/data_dictionary.md) for field definitions and [`docs/financial_validation.md`](docs/financial_validation.md) for reconciliation checks.

## Root-cause findings

These driver-specific values are calculated for the stated investigation windows. They are not the same as broader region/category totals that may appear in report-level cards.

| Case / scope | Actual | Plan | Variance | Driver evidence |
|---|---:|---:|---:|---|
| Europe · Shared Services · May–Sep | $1,992,598.61 | $1,585,930.53 | **+$406,668.08 (+25.64%)** | Vendor rate index **1.25284** |
| APAC · Infrastructure · Internal Labor · Jul–Sep | $486,815.03 | $410,196.06 | **+$76,618.97 (+18.68%)** | Labor hours index **1.17258** |
| North America · Business Applications · Software & Licenses · Apr–Sep | $328,854.75 | $455,830.47 | **−$126,975.72 (−27.86%)** | Active license utilization index **0.63125** |
| LATAM · Infrastructure · Cloud & Infrastructure · Aug–Sep | $194,283.21 | $146,285.04 | **+$47,998.17 (+32.81%)** | Cloud consumption index **1.32862** |

Interpretation:

- **Europe:** Vendor-rate pressure is consistent with the Shared Services overspend. Review rate cards and contract changes, and separate price from volume/service-mix effects.
- **APAC:** Higher labor-hour activity is consistent with Internal Labor overspend. Review overtime, contractor hours, staffing allocation and employee mix.
- **North America:** Low active-license utilization accompanies a Software & Licenses underspend. Reconcile purchased, assigned and active seats before changing renewals.
- **LATAM:** Elevated cloud-consumption indices coincide with overspend in August and September. Review workload growth, idle resources, storage, compute and data egress.

The cost-driver indices are investigative evidence, not causal proof. A driver index alone does not quantify how much of a financial variance it caused.

See [`docs/root_cause_investigation.md`](docs/root_cause_investigation.md) and [`data/root_cause_summary.csv`](data/root_cause_summary.csv) for details.

## Data quality and limitations

The raw extract contains three duplicate business-grain rows and three trailing-space defects in the Region field; the cleaning workflow removes these defects. The cleaned dataset contains six missing Actual values in the historical Jan–Sep period. Future Oct–Dec Actual blanks are expected because those months are forecast periods.

**Do not silently replace missing historical Actuals with zero.** Investigate them and reconcile the final values to the source ledger before treating financial KPIs as final.

Additional limitations:

- All values and driver patterns are synthetic and intentionally designed for training.
- The file contains 2025 only. YoY and Previous YTD measures return blank because 2024 Actuals are unavailable.
- Forecast and Actual do not overlap in this dataset. Forecast WAPE/Accuracy therefore returns blank; historical forecast snapshots would be needed to assess forecast accuracy.
- The six missing historical Actuals may affect reported YTD Actual and variance.
- Cost-driver indices are not additive. Do not sum indices or average unlike driver types together.

## Tools and skills demonstrated

- **Power BI Desktop:** report pages, slicers, drill paths, KPI cards, line/column/bar charts, decomposition tree and tables.
- **DAX:** `CALCULATE`, `FILTER`, `VALUES`, `SUMX`, `AVERAGEX`, `DATEADD`, `SAMEPERIODLASTYEAR`, `DATESINPERIOD`, `REMOVEFILTERS`, `SELECTEDVALUE`, `SWITCH` and `DIVIDE`.
- **Power Query:** type conversion, trim/clean, duplicate handling and QA checks.
- **Python:** pandas-based cleaning and analysis, Matplotlib trend output.
- **Excel:** raw/clean data inspection and practice workbook.
- **Git/GitHub:** version-control workflow and portfolio packaging.

## Repository structure

```text
IT_Expenditure_Analysis_Portfolio/
├── README.md
├── LICENSE
├── requirements.txt
├── IT_Expenditure_Practice.xlsx
├── data/
│   ├── it_expenditure_raw.csv
│   ├── it_expenditure_clean.csv
│   ├── monthly_summary.csv
│   └── root_cause_summary.csv
├── dax/
│   └── measures.dax
├── power_query/
│   └── clean_raw_data.m
├── powerbi/
│   └── README.md
├── scripts/
│   ├── clean_data.py
│   ├── validate_project.py
│   └── analyze_it_spend.py
├── notebooks/
│   └── IT_Expenditure_EDA.ipynb
├── docs/
│   ├── data_dictionary.md
│   ├── dax_reference.md
│   ├── financial_validation.md
│   ├── github_workflow.md
│   ├── powerbi_dashboard_build.md
│   ├── publish_checklist.md
│   └── root_cause_investigation.md
├── images/
│   └── dashboard screenshots
└── outputs/
    └── reproducible analysis summaries and chart
```

## Run locally

Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python scripts/clean_data.py
python scripts/validate_project.py
python scripts/analyze_it_spend.py
```

Open `notebooks/IT_Expenditure_EDA.ipynb` in Jupyter or upload it to Google Colab.

## Power BI file

The Power BI report was built interactively in Power BI Desktop, but the `.pbix`/`.pbip` source file is not included in this package because it has not been uploaded to this workspace. Save your report as a Power BI Project (`.pbip`) into `powerbi/` (recommended for Git versioning), or add your `.pbix` if you prefer a single-file handoff. Follow [`powerbi/README.md`](powerbi/README.md).

## Publish to GitHub

Create an empty repository named `it-expenditure-analysis`, then from this project directory run:

```bash
git init
git add .
git status
git diff --cached
git commit -m "Initial commit: synthetic IT expenditure Power BI case study"
git branch -M main
git remote add origin https://github.com/<YOUR-USERNAME>/it-expenditure-analysis.git
git push -u origin main
```

Replace `<YOUR-USERNAME>` with your GitHub username. A detailed beginner-friendly guide and pre-publication checklist are in `docs/github_workflow.md` and `docs/publish_checklist.md`.

---

**Portfolio note:** This repository is a synthetic analytical case study. Clearly label all results as fictional when discussing the project in interviews or on a resume.
