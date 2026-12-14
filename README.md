# Cracking the Olist Code

**Dataset:** Olist Brazilian E-Commerce (99,441 orders, 2016-2018) **Tools:** Power BI (Power Query, DAX), Python (pandas), PowerPoint

## Questions answered

1. How much revenue did Olist generate, and how fast did it grow?
2. How reliable is delivery - and does late delivery destroy reviews?
3. How satisfied are customers - and why the 1-star / 5-star split?

Deeper dives: why customers don't return, what they buy, and where geography makes delivery worse.

## Key findings

- Late orders average 2.57 stars vs 4.29 for on-time; 46% of late orders get 1 star vs 6.6%.
- Orders shipped across state lines are 53% more likely to be late (9.3% vs 6.0%).
- Sao Paulo sellers ship 71% of orders; the SP -\> Rio de Janeiro lane is late 15.5% of the time (2.5x SP's own same-state rate). Bringing it to the SP benchmark would prevent \~750 late orders and \~300 one-star reviews.
- Only 3.1% of customers ever order a second time.

## What is in this folder

| Path | Contents |
| --- | --- |
| presentation/Cracking\_the\_Olist\_Code\_Visual.pptx | 19-slide presentation |
| dashboard/Power\_bi2\_project.pbix | Power BI dashboard (5 pages: Executive Overview, Delivery \& Operations, Customer Satisfaction, Payments \& Products, Retention) |
| code/olist\_analysis.py | Python script that reproduces the numbers in the presentation |
| code/analysis\_output.txt | Output of that script |
| code/dax\_measures.dax | All DAX measures from the dashboard |
| code/dax\_calculated\_columns.dax | DAX calculated columns (Is Late, Delivery Days, Customer Type, ...) |
| code/power\_query.m | Power Query (M) steps used to load and type the 9 CSV tables |
| code/data\_model\_relationships.txt | Table relationships in the data model |

## How to run

- Python: `pip install pandas`, then `python code/olist_analysis.py <folder with the Olist CSV files>`
- Power BI: open the .pbix in Power BI Desktop (data is already loaded). To refresh, point the sources in Power Query to your local copy of the CSVs.
