# Task 8: Merge, Concatenate, GroupBy & Pivot Table

import pandas as pd

orders = pd.DataFrame({
    "order_id":[101,102,103,104,105],
    "region":["west","north","west","south","north"],
    "category":["electronics","furniture","office","electronics","furniture"]
})

order_amounts = pd.DataFrame({
    "order_id":[101,102,103,104,105],
    "revenue":[1200,850,300,950,640],
    "units":[2,1,5,1,2]
})

merged = pd.merge(orders,order_amounts, on="order_id", how="inner")
print("Merged DataFrame")
print(merged)

print("--------------------------------------")
print("Concatenate additional dataframe: ")
extra_orders = pd.DataFrame({
    "order_id": [106,107],
    "region":["south","west"],
    "category": ["office","electronics"],
    "revenue":[420,1500],
    "units":[6,3]
})
combined = pd.concat([merged,extra_orders],ignore_index=True)
print(combined)

print("--------------------------------------------")
print("groupby region and summary")
grouped_summ = combined.groupby("region").agg(
    total_revenue=("revenue","sum"),
    avg_revenue=("revenue","mean"),
    order_count=("order_id","count"),
    min_revenue=("revenue","min"),
    max_revenue=("revenue","max")
)

print(grouped_summ)

print("--------------------------------------------")
print("Pivot Table (Revenue by Region & Category)")

pivot_revenue = pd.pivot_table(
    combined,
    values="revenue",
    index="region",
    columns="category",
    aggfunc="sum",
    fill_value=0,
    margins=True,
)
print(pivot_revenue)