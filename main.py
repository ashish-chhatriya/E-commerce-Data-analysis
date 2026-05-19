import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df_orders = pd.read_csv(r"C:\Users\ASHISH\Downloads\archive (4)\olist_orders_dataset.csv")
df_ordered_items = pd.read_csv(r"C:\Users\ASHISH\Downloads\archive (4)\olist_order_items_dataset.csv")
df_payments = pd.read_csv(r"C:\Users\ASHISH\Downloads\archive (4)\olist_order_payments_dataset.csv")

#merging the datasets and making pivot table
df = pd.merge(df_orders, df_ordered_items, on="order_id").merge(df_payments, on="order_id")
df_pivot = pd.pivot_table(df,index="order_id",columns="payment_type",values="payment_value",aggfunc="sum")
df_pivot = df_pivot.fillna(0)
df_totals = df_pivot.sum()

# 4. plotting the data
df_totals.plot(
    kind='bar', 
    title='Total Revenue by Payment Type',
    xlabel='Payment Type',
    ylabel='Total Payment Value (BRL)'
)
plt.xticks(rotation=0)
plt.show()
"""now we see number of delivered items"""
df["order_status"]=np.where(df["order_status"]=="delivered","delivered","Failures")
df_deliverystatus=df.groupby("order_status")["order_id"].count()
print(df_deliverystatus)
#plotting
plt.figure(figsize=(8, 5))
df_deliverystatus.plot(
    kind='pie', 
    autopct='%1.1f%%', #to calculate percentaqge 
    title="Breakdown of Order Statuses",
)
plt.show()

"""now we analyse reviews to see customer satisfaction"""
df_order_reviews = pd.read_csv(r"C:\Users\ASHISH\Downloads\archive (4)\olist_order_reviews_dataset.csv")
df2 = pd.merge(df_orders, df_order_reviews , on="order_id")
df_pl=df2.groupby("review_score")["order_id"].count()
plt.figure(figsize=(5, 3))
df_pl.plot(kind='line',
           xlabel='review',
           ylabel="number of people"
           )
plt.xticks(rotation=0)
plt.show()