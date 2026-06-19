import pandas as pd

df = pd.read_csv("data_all.csv")

df["salary_yearly"] = df["salary"] * 12

max_hours = df["hours_worked"].max()
df["hours_percent"] = (df["hours_worked"] / max_hours) * 100

df["salary_per_hour"] = df["salary"] / df["hours_wored"]
print(df.head())