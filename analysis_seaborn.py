import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("sales.csv")

sns.barplot(x="Region", y="Profit", data=df)
plt.show()

sns.heatmap(
    df.pivot_table(values="Sales", index="Region", columns="Category", aggfunc="sum"),
    annot=True
)
plt.show()
