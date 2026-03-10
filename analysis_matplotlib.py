import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("sales.csv")
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Year"] = df["Order Date"].dt.year
y = df.groupby("Year")["Sales"].sum()
plt.plot(y.index, y.values)
plt.xlabel("Year")
plt.ylabel("Sales")
plt.title("Yearly Sales")
plt.show()
