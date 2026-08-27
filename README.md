# Coffee Sales Analysis — Excel Dashboard & Python Reproduction

Interactive Excel sales dashboard for a fictional/sample coffee retailer, with a
Python reproduction of the underlying analysis for transparency and portability.

Author: Duy (Charlie) Pham — Data Analyst, Sydney

## Business problem

A coffee retailer's transactional order data was sitting in a flat table with
no way for a manager to quickly see where revenue was coming from, who the
best customers were, or how sales moved month to month. The goal of this
project was to turn 1,000 raw order line items into a self-service dashboard
a non-technical stakeholder could filter and read in seconds, and to back
every number in it with a reproducible calculation.

## Data

Source file: [`coffeeOrdersData.xlsx`](coffeeOrdersData.xlsx) (single workbook,
7 sheets). No other source files (notebook, Word doc) exist in this folder —
the workbook itself, plus this README and the Python script, are the complete
deliverable.

| Sheet | Rows (excl. header) | Contents |
|---|---|---|
| `Dashboard` | — | The interactive dashboard canvas: 3 pivot charts, 1 timeline slicer (Order Date), 3 selection slicers (Size, Roast Type Name, Loyalty Card). Holds no cell data of its own — verified via the workbook's `xl/drawings`, `xl/slicers` and `xl/timelines` XML parts. |
| `TotalSales` | 44 | Pivot table: monthly revenue by coffee type, Jan 2019 – Aug 2022. Feeds the "Total Sales Over Time" line chart. |
| `CountryBarChart` | 3 | Pivot table: revenue by country. Feeds the "Sales by Country" bar chart. |
| `Top5Customers` | 5 | Pivot table: the 5 highest-revenue customers (listed ascending). Feeds the "Top 5 Customers" bar chart. |
| `orders` | 1,000 | Transaction line items: order ID, date, customer, product, quantity, unit price, sales value, coffee type, roast, size, loyalty flag. This is the source table every pivot and every chart in this project derives from. |
| `customers` | 1,000 | Customer master list (ID, name, contact, address, country, loyalty flag). 913 of these 1,000 customers appear in `orders`; the remaining 87 have no recorded purchase. |
| `products` | 48 | Product catalogue: 4 coffee types (Arabica, Excelsa, Liberica, Robusta) × 3 roasts (Light, Medium, Dark) × 4 pack sizes (0.2 kg, 0.5 kg, 1 kg, 2.5 kg), each with unit price, price per 100 g, and a per-unit profit figure. |

**Dashboard mechanics, verified by inspecting the workbook's XML parts**
(`xl/pivotTables`, `xl/slicerCaches`, `xl/timelines`): all three pivot tables
share one pivot cache built from the `orders` sheet, and the timeline plus all
three slicers are wired to all three pivot tables simultaneously — so moving
the Order Date timeline or clicking any slicer value updates all three charts
on the Dashboard sheet at once, with no add-ins. The dashboard shows **3**
linked chart views: a line chart (revenue over time), a bar chart (revenue by
country), and a bar chart (top 5 customers).

**Currency note:** the workbook's own "Total Sales Over Time" chart is titled
with a "USD" axis label, and all monetary figures below are reported as
**US$** to match the source data exactly. They have not been converted to
A$, since no exchange rate or conversion basis exists in the source file and
inventing one would misstate the numbers. This is a sample/practice dataset,
not a record of real revenue.

## Approach

1. Read every sheet in the workbook with `openpyxl`/`pandas` and inspected the
   raw XML (pivot caches, slicer caches, timeline, chart definitions) to
   confirm what the dashboard actually contains, rather than assuming.
2. Cross-checked each pre-built pivot sheet (`TotalSales`, `CountryBarChart`,
   `Top5Customers`) against an independent `pandas.groupby` computation on the
   raw `orders` sheet. All three matched exactly (see Results).
3. Computed additional breakdowns not present as pre-built pivots in the
   workbook: roast type, coffee type, pack size, and loyalty-card revenue
   share.
4. Reproduced the dashboard's headline views as standalone matplotlib charts
   ([`scripts/analyze_sales.py`](scripts/analyze_sales.py)) so the analysis
   doesn't depend on opening Excel.

## Results

All figures below are computed by [`scripts/analyze_sales.py`](scripts/analyze_sales.py)
directly from the `orders` sheet, and were cross-checked against the
workbook's own `TotalSales`, `CountryBarChart` and `Top5Customers` pivot
sheets (exact match).

**Headline numbers**

| Metric | Value |
|---|---|
| Total revenue | US$45,134.26 |
| Order line items | 1,000 |
| Distinct orders | 957 |
| Distinct customers who purchased | 913 (of 1,000 in the customer master) |
| Average order value | US$47.16 |
| Date range | 2 Jan 2019 – 19 Aug 2022 (44 months) |
| Countries sold into | 3 (United States, Ireland, United Kingdom) |

**Revenue by country**

| Country | Revenue | Share |
|---|---|---|
| United States | US$35,638.89 | 79.0% |
| Ireland | US$6,696.87 | 14.8% |
| United Kingdom | US$2,798.51 | 6.2% |

Chart: [`outputs/sales_by_country.png`](outputs/sales_by_country.png)

**Top 5 customers by lifetime revenue**

| Customer | Revenue |
|---|---|
| Allis Wilmore | US$317.07 |
| Brenn Dundredge | US$307.05 |
| Terri Farra | US$289.11 |
| Nealson Cuttler | US$281.68 |
| Don Flintiff | US$278.01 |

Chart: [`outputs/top5_customers.png`](outputs/top5_customers.png). Note the
spread here is narrow (US$278–US$317) — with 913 purchasing customers
against only 957 orders, most customers buy once, so there is no single
"whale" account driving revenue.

**Revenue by roast type**

| Roast | Revenue | Share |
|---|---|---|
| Light | US$17,354.47 | 38.5% |
| Medium | US$14,600.48 | 32.3% |
| Dark | US$13,179.32 | 29.2% |

Chart: [`outputs/roast_type_share.png`](outputs/roast_type_share.png)

**Revenue by coffee type** (not charted, computed for completeness): Excelsa
US$12,306.44, Liberica US$12,054.08, Arabica US$11,768.50, Robusta
US$9,005.25 — the top three are within about 4.6% of each other; Robusta is
the clear laggard at roughly 73% of Excelsa's revenue.
<!-- Spread and ratio corrected (previously "within 3%" / "roughly 75%") —
[verified from coffeeOrdersData.xlsx, orders sheet: 12,306.44 vs 11,768.50 =
4.57% spread; 9,005.25 / 12,306.44 = 73.2%]. -->



**Revenue by pack size**: 2.5 kg bags account for US$23,785.57 (52.7% of
revenue) despite being one of four sizes — the largest pack size dominates
by value, consistent with a per-kg discount structure in the product catalogue.

**Loyalty card**: customers with a loyalty card generated US$20,917.85
(46.3% of revenue) across 479 line items (avg US$43.67/line); non-members
generated US$24,216.41 (53.7%) across 521 line items (avg US$46.48/line).
In this dataset, loyalty-card holders do **not** spend more per line item —
worth flagging rather than assuming loyalty programs are always associated
with higher average spend.

**Monthly trend**: revenue is volatile month to month (range US$244 in Aug
2022 — a part month, the data stops on 19 Aug — to US$1,798 in Feb 2020) with
no obvious seasonal pattern or sustained growth trend visible across the 44
months.
<!-- Range corrected (previously "roughly US$305–US$1,795") — [verified from
coffeeOrdersData.xlsx, orders sheet: monthly min 244.25 (2022-08), max
1,798.34 (2020-02); lowest full month is 300.40 (2020-08)]. -->
 Chart: [`outputs/monthly_revenue_trend.png`](outputs/monthly_revenue_trend.png)

**Estimated profit** (derived, not in the original pivots): joining `orders`
to `products` on Product ID and multiplying each line's `Profit` (per unit)
by `Quantity` gives an estimated total profit of **US$4,520.22**, an overall
margin of **~10.0%** of revenue. Whether the `products.Profit` column is
genuinely per-unit profit is unconfirmed (cost basis unknown/not in the
workbook) — it is an estimate based on an assumption about what that column
represents; see Open items below.

## Business value (for a non-technical reader)

- **Where the money comes from**: almost 4 out of every 5 dollars comes from
  the United States (79%). A manager deciding where to invest marketing
  budget can see immediately that Ireland and the UK are minor markets by
  comparison.
- **No single customer to protect or lose sleep over**: the largest customer
  is only US$317 of US$45,134 in total revenue (well under 1%), so the
  business isn't exposed to losing one big account — but it also means
  there's no obvious VIP segment to reward yet.
- **Loyalty card isn't paying off in average spend**: card holders spend
  slightly less per order line than non-members in this data, which is worth
  investigating before assuming the loyalty programme is working as intended.
- **Big bags drive revenue**: over half of revenue comes from the largest
  (2.5 kg) pack size — useful for stock and promotion planning.
- **One filter, three views, no Excel add-ins**: the dashboard lets a manager
  pick a date range, roast, pack size or loyalty status and see revenue by
  time, country and top customers update together, without needing to touch
  a formula or open a separate report.
  <!-- "four views" corrected to "three" for consistency with the Data section
  — [verified from xl/charts: chart1 line "Total Sales Over Time", chart2 bar
  "Sales by Country", chart3 bar "Top 5 Customers" — three charts only]. -->

## Skills demonstrated

- Excel: pivot tables, pivot charts, slicers, a timeline control, and a
  linked dashboard sheet — built without add-ins.
- Python data analysis: `pandas` for aggregation and cross-validation,
  `openpyxl` for reading a real-world `.xlsx` workbook, `matplotlib` for
  publication-quality charts.
- Data verification: independently reproducing every pre-built Excel pivot
  from the raw transaction table to confirm the dashboard's numbers are
  correct, rather than taking them on faith.
- Reverse-engineering a workbook's structure (pivot caches, slicer caches,
  timeline XML) to document how the interactivity actually works.
- Honest reporting: flagging an unverifiable assumption (the profit margin
  estimate) as an open item rather than presenting it as confirmed fact.

## Reproduction steps

Requires Python 3.10+.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/analyze_sales.py
```

This reads `coffeeOrdersData.xlsx`, prints the headline metrics table to the
console, writes `outputs/metrics_summary.csv`, and regenerates all four PNG
charts in `outputs/`.

To explore the interactive dashboard itself, open `coffeeOrdersData.xlsx` in
Excel (Windows or Mac) and go to the `Dashboard` sheet — use the Order Date
timeline or the Size / Roast Type / Loyalty Card slicers to filter all three
charts at once.

## Project structure

```
.
├── README.md                    # This file
├── requirements.txt              # pandas, openpyxl, matplotlib
├── .gitignore
├── coffeeOrdersData.xlsx         # Source workbook (unchanged) — dashboard + raw data
├── scripts/
│   └── analyze_sales.py          # Reproduces all metrics and charts from the xlsx
└── outputs/
    ├── monthly_revenue_trend.png
    ├── top5_customers.png
    ├── sales_by_country.png
    ├── roast_type_share.png
    └── metrics_summary.csv       # Headline metrics, regenerated by the script
```

## Limitations

- Sample/practice dataset — country coverage is limited to 3 markets, and
  transaction volume (1,000 line items) is small enough that month-to-month
  revenue is noisy; no seasonality claim is made because none is
  statistically supportable at this volume.
- The estimated profit margin (~10.0%) assumes `products.Profit` is a
  reliable per-unit profit figure; the workbook does not document how that
  column was derived, so it is reported as an estimate, not a verified fact
  (see Open items below).
- No customer-level segmentation (e.g. RFM) was attempted — 888 of the 913
  purchasing customers (97%) placed exactly one order, so there isn't enough
  repeat-purchase history in this dataset to support it meaningfully.
  <!-- Corrected from "913 of 957 orders being one-off purchases", which
  conflated customers with orders — [verified from coffeeOrdersData.xlsx,
  orders sheet: 913 distinct Customer IDs, 957 distinct Order IDs, 888
  customers with exactly one distinct Order ID]. -->

## Open items

- TODO(charlie): confirm whether the `products.Profit` column in
  `coffeeOrdersData.xlsx` is genuinely per-unit profit (cost basis
  unknown/not documented in the workbook) before quoting the ~10.0% margin
  figure in an interview.
## What I did next

## The question left open
The dashboard existed, but no sales figure had been published. I rebuilt its joins and aggregations from the workbook so the sales lead has auditable numbers.

## What I ran
I validated many-to-one customer and product joins, reconciled Sales exactly to quantity × unit price, and aggregated time, country, customer, roast, pack size and loyalty views.

## What came back
| Measure | Real result |
|---|---:|
| Revenue (workbook currency) | 45,134.25 |
| Distinct orders / lines | 957 / 1,000 |
| Customers / products | 913 / 48 |
| Date range | 2019-01-02 to 2022-08-19 |
| Average order value | 47.16 |
| Leading country share | United States — 79.0% |
| Top-five customer share | 3.3% |

![Revenue over time](outputs/next-steps/coffee_revenue_over_time.png)
![Revenue by country](outputs/next-steps/coffee_revenue_by_country.png)
![Top customers](outputs/next-steps/coffee_top5_customers.png)
![Loyalty comparison](outputs/next-steps/coffee_loyalty_comparison.png)

## What it means for the sales lead
Revenue is geographically concentrated: the United States contributes 79.0%. Customer concentration is low—the top five account for only 3.3%—so account strategy should not focus only on a handful of buyers. Loyalty-card holders have a lower observed AOV (45.08) than non-holders (49.12).

## Updated recommendation
> **Recommendation.** Protect the United States base, develop country-specific acquisition plans, and test loyalty offers experimentally before claiming incremental value.

## What I would not claim
The workbook gives no currency label, so figures are labelled “workbook currency”, not A$. Loyalty status is observational and does not identify causal impact.
