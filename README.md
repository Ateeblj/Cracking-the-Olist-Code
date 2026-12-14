# Cracking the Olist Code

### End-to-end analysis of 99,441 Brazilian e-commerce orders: revenue, delivery performance, customer satisfaction and retention

![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-Measures-blue)
![Power Query](https://img.shields.io/badge/Power%20Query-M-green)
![Python](https://img.shields.io/badge/Python-pandas-3776AB?logo=python&logoColor=white)
![PowerPoint](https://img.shields.io/badge/PowerPoint-19%20slides-D24726?logo=microsoftpowerpoint&logoColor=white)

---

## Overview

Olist is a Brazilian marketplace that connects small independent sellers to large retail channels. This project analyzes the public **Olist Brazilian E-Commerce dataset** (99,441 orders, Sep 2016 - Oct 2018) to find out what drives revenue, why customers leave bad reviews, and why almost nobody comes back for a second purchase.

The work covers the full analytics workflow: cleaning and modeling the data in **Power Query**, building an interactive **Power BI** dashboard with **DAX**, validating the headline numbers independently with **Python (pandas)**, and presenting the story in a **19-slide deck**.

## Business Questions

1. How much revenue did Olist generate, and how fast did it grow?
2. How reliable is delivery, and does late delivery hurt reviews?
3. How satisfied are customers, and why do ratings split into 1-star and 5-star?

Deeper dives: why customers do not return, what they buy, and where geography makes delivery worse.

## Key Findings

| Finding | Result |
|---|---|
| Total product revenue | **R$13.59M** (R$16.0M in total payments, freight excluded from revenue) |
| Average order value | **R$136.68** |
| Average review score | **4.09 / 5** (58% of reviews are 5-star) |
| On-time delivery rate | **91.9%**, with a 12.1 day average delivery time |
| Late delivery vs. reviews | Late orders average **2.57 stars vs 4.29** for on-time. **46%** of late orders get 1 star vs **6.6%** |
| Cross-state shipping | Cross-state orders are **53% more likely to be late** (9.3% vs 6.0%) |
| São Paulo -> Rio de Janeiro lane | **15.5%** late, about **2.5x** São Paulo's own same-state rate. Fixing this one lane could prevent roughly **750 late orders** and **300 one-star reviews** |
| Retention | Only **3.1%** of customers ever order a second time, and one-time buyers make up about 94% of revenue |
| Bad review hotspots | 5 categories account for more than half of all 1-star reviews (Bed/Bath/Table, Furniture & Decor, Computers, Health & Beauty, Sports & Leisure) |

### Recommendations

- **Audit the SP -> RJ carrier route** and consider a regional cross-dock near Rio de Janeiro.
- **Quote more realistic delivery estimates** on high-delay lanes so fewer orders are flagged late.
- **Launch a simple loyalty or post-purchase campaign** to convert the 97% of one-time buyers.
- **Focus quality and delivery improvements** on the five categories driving most 1-star reviews.

## Dashboard

The Power BI report has **5 pages**:

| Page | What it shows |
|---|---|
| Executive Overview | Revenue, orders, AOV, review score and on-time rate at a glance |
| Delivery & Operations | Delivery time, late rate and cross-state performance |
| Customer Satisfaction | Review score distribution and what drives 1-star reviews |
| Payments & Products | Payment methods and category performance |
| Retention | One-time vs. repeat customers and their spending |

<!-- Add dashboard screenshots here, for example: ![Executive Overview](images/executive_overview.png) -->

## Data Model

A star-style schema with `orders` at the center and `order_items` carrying the revenue (price + freight). Customers, products, sellers, payments and reviews connect to it as lookup tables through many-to-one relationships. Full relationship list: [`code/data_model_relationships.txt`](code/data_model_relationships.txt).

```
customers ──┐
payments  ──┼── orders ── order_items ──┬── products ── category_translation
reviews   ──┘                           └── sellers
```

## Repository Structure

```
Portfolio_Project_1/
├── dashboard/
│   └── Power_bi2_project.pbix          # Power BI dashboard (5 pages)
├── presentation/
│   └── Cracking_the_Olist_Code_Visual.pptx   # 19-slide presentation
├── code/
│   ├── olist_analysis.py               # Python script that reproduces the key numbers
│   ├── analysis_output.txt             # Output of that script
│   ├── dax_measures.dax                # All DAX measures
│   ├── dax_calculated_columns.dax      # Calculated columns (Is Late, Delivery Days, Customer Type, ...)
│   ├── power_query.m                   # Power Query steps for loading and typing the 9 tables
│   └── data_model_relationships.txt    # Table relationships
└── README.md
```

## Methodology

- **Data preparation:** 9 CSV files loaded and typed in Power Query (see `power_query.m`).
- **Late flag:** an order is late when `order_delivered_customer_date` is after `order_estimated_delivery_date`.
- **Same vs. cross-state:** the customer's state is compared with the state of the seller on the order's first item.
- **Retention:** customers are identified by `customer_unique_id`, and anyone with more than one order counts as a repeat customer.
- **Validation:** the Python script recomputes the main findings outside Power BI as a cross-check.

### DAX highlights

```dax
On-Time Delivery % =
DIVIDE(
    CALCULATE([Delivered Orders],
        olist_orders_dataset[order_delivered_customer_date] <= olist_orders_dataset[order_estimated_delivery_date]),
    [Delivered Orders]
)
```

Other measures include Total Revenue, Average Order Value, Cancellation Rate, Repeat Customer Rate and a RANKX-based category ranking of 1-star reviews. See [`code/dax_measures.dax`](code/dax_measures.dax).

## How to Run

### Python

1. Download the [Olist dataset from Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) and unzip the CSV files into a folder.
2. Install the dependency and run the script:

```bash
pip install pandas
python code/olist_analysis.py path/to/olist_csv_folder
```

The output matches `code/analysis_output.txt`.

### Power BI

1. Open `dashboard/Power_bi2_project.pbix` in **Power BI Desktop**. The data is already loaded.
2. To refresh, go to **Transform data -> Data source settings** and point each source to your local copy of the CSV files. The original file paths in `power_query.m` are local to the author's machine.

## Notes

- The Python script reports **96,470** delivered orders because it drops orders with missing delivery dates. The dashboard and slides show **96,478** delivered orders. All findings are consistent across both.
- Dataset: Olist Brazilian E-Commerce Public Dataset (Kaggle), anonymized real commercial data from 2016-2018.

## Tools

Power BI (Power Query, DAX) · Python (pandas) · PowerPoint

## Author

**Ateeb Aslam** - Software Engineering student, COMSATS University Islamabad, Lahore Campus

[Portfolio](https://ateebaslam.netlify.app) · [GitHub](https://github.com/Ateeblj)
