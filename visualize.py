# Learn how to SEE your data using graphs before using ML.

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("api_logs.csv")

# print(df["status"].value_counts())
# print(df)

# df["status"].value_counts().plot(kind="bar")
# df["status"].value_counts().plot(kind="line")
# df["status"].value_counts().plot(kind="pie")
df.groupby("endpoint")["response_time"].mean().plot(kind="bar")     # mean = average
plt.show()