import pandas as pd

df = pd.read_csv("sales.csv")
df["Sales"].fillna(df["Sales"].mean(), inplace=True)
df["Profit"].fillna(0, inplace=True)
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month
print(df.groupby("Year")["Sales"].sum())
print(df.groupby("Region")["Profit"].sum())
