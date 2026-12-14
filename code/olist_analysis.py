"""Olist e-commerce analysis - reproduces the key numbers used in the presentation.

Usage:  python olist_analysis.py <folder with the Olist CSV files>
Needs:  pip install pandas
"""
import sys
import pandas as pd

folder = sys.argv[1] if len(sys.argv) > 1 else "."
read = lambda name, **kw: pd.read_csv(f"{folder}/{name}.csv", **kw)

dates = ["order_purchase_timestamp", "order_delivered_customer_date", "order_estimated_delivery_date"]
orders = read("olist_orders_dataset", parse_dates=dates)
customers = read("olist_customers_dataset")
items = read("olist_order_items_dataset")
sellers = read("olist_sellers_dataset")
reviews = read("olist_order_reviews_dataset")

# ---- 1. Delivered orders and the late flag (delivered after the estimated date) ----
d = orders[orders.order_status == "delivered"].dropna(
    subset=["order_delivered_customer_date", "order_estimated_delivery_date"]).copy()
d["late"] = d.order_delivered_customer_date > d.order_estimated_delivery_date
print(f"Delivered orders: {len(d):,} | late rate: {d.late.mean():.2%}")

# ---- 2. Late delivery vs review score ----
r = d.merge(reviews[["order_id", "review_score"]], on="order_id").dropna(subset=["review_score"])
dist = (r.groupby("late").review_score.value_counts(normalize=True).unstack().mul(100).round(1))
dist.index = ["On-time", "Late"]
print("\nReview score distribution (% of orders):\n", dist)
print("\nAverage review score:\n", r.groupby("late").review_score.mean().round(2).rename({False: "On-time", True: "Late"}))

# ---- 3. Same-state vs cross-state delivery ----
d = d.merge(customers[["customer_id", "customer_state"]], on="customer_id")
seller_state = (items[items.order_item_id == 1][["order_id", "seller_id"]]
                .merge(sellers[["seller_id", "seller_state"]], on="seller_id"))
d = d.merge(seller_state[["order_id", "seller_state"]], on="order_id").dropna(subset=["seller_state"])
d["cross_state"] = d.seller_state != d.customer_state
g = d.groupby("cross_state").late.agg(orders="size", late_orders="sum", late_rate="mean")
g.index = ["Same state", "Cross state"]
g["late_rate"] = (g.late_rate * 100).round(2)
print("\nSame-state vs cross-state:\n", g)
print(f"Cross-state orders are {g.late_rate['Cross state'] / g.late_rate['Same state'] - 1:.0%} more likely to be late")

# ---- 4. Deep dive: Sao Paulo (SP) sellers -> destination states ----
sp = d[d.seller_state == "SP"]
lane = sp.groupby("customer_state").late.agg(orders="size", late_rate="mean")
lane["late_rate"] = (lane.late_rate * 100).round(2)
print("\nSP sellers: share of all orders = {:.0%}".format(len(sp) / len(d)))
print("SP -> top destinations by volume:\n", lane.sort_values("orders", ascending=False).head(6))

rj, same = sp[sp.customer_state == "RJ"], sp[sp.customer_state == "SP"]
saved = rj.late.sum() - len(rj) * same.late.mean()
one_star_gap = (r[r.late].review_score == 1).mean() - (r[~r.late].review_score == 1).mean()
print(f"\nIf SP->RJ matched SP's own same-state late rate ({same.late.mean():.1%}): "
      f"~{saved:.0f} fewer late orders, ~{saved * one_star_gap:.0f} fewer 1-star reviews")

# ---- 5. Retention: one-time vs repeat customers ----
c = customers.merge(orders[["customer_id", "order_id"]], on="customer_id")
per_cust = c.groupby("customer_unique_id").order_id.nunique()
print(f"\nUnique customers: {len(per_cust):,} | repeat customers: {(per_cust > 1).mean():.2%}")
