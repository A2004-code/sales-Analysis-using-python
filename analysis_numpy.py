import numpy as np
import pandas as pd
df = pd.read_csv("sales.csv")
sales = df["Sales"].to_numpy()
profit = df["Profit"].to_numpy()
print(np.sum(sales))
print(np.mean(sales))
print(np.max(sales))
print(np.min(sales))
print(round(np.sum(profit) / np.sum(sales) * 100, 2))
