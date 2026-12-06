# Root-Cause Investigation — Synthetic FY2025 IT Expenditure

## Executive summary

The synthetic FY2025 dataset shows YTD Actual expenditure of **$53,763,295.19** against YTD Plan of **$53,157,856.61**, a preliminary variance of **+$605,438.58 (+1.14%)** for January–September 2025. Based on Jan–Sep Actual plus Oct–Dec Forecast, the full-year Latest Estimate is **$73,269,167.27**, or **+$1,289,389.31 (+1.79%)** versus the full-year Plan of **$71,979,777.96**.

> **Data disclaimer:** This is synthetic training data. No figure describes a real company or employer. Six historical Actual values are blank; reported YTD Actual and related variances exclude those blanks and remain provisional until the records are reconciled.

## Financial context

| Measure | Amount |
|---|---:|
| YTD Plan (Jan–Sep) | $53,157,856.61 |
| YTD Actual (Jan–Sep) | $53,763,295.19 |
| YTD variance | +$605,438.58 |
| YTD variance % | +1.14% |
| YTD budget utilization | 101.14% |
| Remaining Plan (Oct–Dec) | $18,821,921.35 |
| Remaining Forecast (Oct–Dec) | $19,505,872.08 |
| Remaining-period Forecast vs Plan | +$683,950.73 (+3.63%) |
| Full-year Plan | $71,979,777.96 |
| Full-year Latest Estimate (YTD Actual + remaining Forecast) | $73,269,167.27 |
| Latest Estimate vs Plan | +$1,289,389.31 (+1.79%) |

## Four driver-specific investigations

The periods below are the observation windows used in the investigation. These amounts are restricted to the indicated driver-specific records, not broad category totals shown by some page-level KPI cards.

### 1. Europe — Shared Services — Vendor rate index

**Investigation window:** May–September 2025.

| Metric | Result |
|---|---:|
| Actual | $1,992,598.61 |
| Plan | $1,585,930.53 |
| Variance | **+$406,668.08** |
| Variance % | **+25.64%** |
| Average vendor-rate index | **1.25284** |

The vendor-rate index remained near 1.25 throughout the five observed months (May 1.2536, June 1.2537, July 1.2518, August 1.2562, September 1.2490). This is consistent with sustained vendor-rate pressure in the seeded scenario.

Business-area variances: Operations +$118,498.37; Sales +$105,416.22; Corporate +$95,262.99; Finance +$87,490.50.

**Interpretation:** Higher vendor rates are a plausible and intentionally planted contributor. The index does not by itself isolate the dollar impact of price from changes in service volume or mix.

**Recommended actions:** Review contract rate cards, change orders, renewal terms and service volumes. Reconcile billed rates to negotiated rates. Separate price, volume and mix effects before final cost attribution.

### 2. APAC — Infrastructure — Internal Labor — Labor hours index

**Investigation window:** July–September 2025. The broader report date slicer may show Jan–Sep, but the labor-hours driver-specific records in the segment are present for Jul–Sep.

| Metric | Result |
|---|---:|
| Actual | $486,815.03 |
| Plan | $410,196.06 |
| Variance | **+$76,618.97** |
| Variance % | **+18.68%** |
| Average labor-hours index | **1.17258** |

Monthly labor-hours index: July 1.1758, August 1.1658, September 1.1762. The index indicates labor activity above the baseline in this synthetic scenario.

Business-area variances: Operations +$22,893.16; Sales +$19,215.68; Corporate +$18,351.02; Finance +$16,159.11.

**Interpretation:** Higher labor-hour activity is consistent with the overspend. It does not prove the full variance was caused by hours; overtime premium, wage rates, contractor mix and staffing mix also matter.

**Recommended actions:** Compare planned and actual hours by cost center; review overtime, contractor usage, vacancy backfill, on-call rotations and workload distribution. Pair operational hours data with payroll or vendor-rate records before attributing all cost growth to hours.

### 3. North America — Business Applications — Software & Licenses — Active license utilization

**Investigation window:** April–September 2025.

| Metric | Result |
|---|---:|
| Actual | $328,854.75 |
| Plan | $455,830.47 |
| Variance | **−$126,975.72** |
| Variance % | **−27.86%** |
| Average active-license utilization index | **0.63125** |

The driver unit is “Share of purchased seats”; an index near 0.63 is consistent with roughly 63% active utilization, subject to confirming the metric definition and numerator/denominator. All four business areas underspent. Operations had the largest underspend (−$37,695.23), followed by Sales (−$32,751.20), Corporate (−$29,699.93) and Finance (−$26,829.36).

**Interpretation:** Low active-license utilization alongside underspending suggests potential excess purchased capacity. Underspending is not automatically beneficial; it can also reflect delayed deployment or unmet demand.

**Recommended actions:** Reconcile purchased, assigned and active seats; check contract minimums and renewal dates; reclaim or reassign idle seats; downgrade unused tiers or adjust renewals only after confirming business need and contract terms.

### 4. LATAM — Infrastructure — Cloud & Infrastructure — Cloud consumption index

**Investigation window:** August–September 2025. The driver-specific cloud observations available in the filtered scope occur in these two months, even if the date slicer spans January–September.

| Metric | Result |
|---|---:|
| Actual | $194,283.21 |
| Plan | $146,285.04 |
| Variance | **+$47,998.17** |
| Variance % | **+32.81%** |
| Average cloud-consumption index | **1.32862** |

Monthly index: August 1.3325 and September 1.3247. Consumption stayed elevated but eased slightly in September; the available data does not support saying it accelerated throughout the full nine months.

Business-area variances: Operations +$14,672.58; Sales +$12,283.47; Corporate +$10,940.24; Finance +$10,101.88. Operations is the largest contributor in this scope.

**Interpretation:** Elevated cloud consumption is consistent with the overspend in August–September. The index does not identify which workloads or services caused the increase.

**Recommended actions:** Inspect compute, storage, database, data-transfer and egress usage by service and workload; identify idle or oversized resources; review tagging and chargeback; set budgets and alerts; apply rightsizing after validating workload and service requirements.

## Regional YTD context

| Region | Plan | Actual | Variance | Variance % |
|---|---:|---:|---:|---:|
| Europe | $14,657,541 | $15,115,109 | +$457,568 | +3.12% |
| APAC | $12,129,818 | $12,242,383 | +$112,565 | +0.93% |
| LATAM | $10,129,209 | $10,200,045 | +$70,836 | +0.70% |
| North America | $16,241,289 | $16,205,759 | −$35,530 | −0.22% |

Amounts rounded to nearest dollar. Regional totals reconcile to the YTD company view subject to six missing historical Actual values.

## Method and caveats

1. Clean and standardize the raw file: trim text, convert dates and numeric columns, and remove duplicate business-grain rows.
2. Compare Actual and Plan over the same selected period.
3. Isolate driver-specific records using `CostDriverMetric` and the region, IT area, cost element and date scope.
4. Use `Average Cost Driver Index` only within a single driver metric. Different driver indices are not directly comparable or additive.
5. Treat the driver relationships as hypotheses supported by the designed synthetic data, not causal proof.
6. Reconcile missing Actual records and validate all inputs to the finance ledger before financial sign-off.

## Important scope distinction

The Power BI report includes both broader category-level cards and driver-filtered tables. Examples of different scopes include:

- APAC Infrastructure/Internal Labor broad page variance vs labor-hours-only driver table.
- North America Software & Licenses broad page variance vs active-license-utilization-only table.
- LATAM Cloud & Infrastructure broad page variance vs cloud-consumption-only table.

Do not compare or present these as if they were the same population. The four case amounts in this document are the driver-specific periods listed above.
