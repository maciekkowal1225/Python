import pandas as pd

df = pd.read_csv("data_all.csv")
print(df[df["salary"] > 7000])
print(df[df["department"] == "IT"])
print(df.iloc[:10][["age", "salary"] ])
print(df[(df["hours worked"] > 150) & (df["age"] < 40 )])