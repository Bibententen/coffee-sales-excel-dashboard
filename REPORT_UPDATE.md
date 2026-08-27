# What I did next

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
