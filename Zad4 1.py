import pandas as pd
df = pd.read_csv("data_all.csv")

grouped = df.groupby("department").agg({
    "salary": "mean",
    "hours_worked": "sum",
    "id": "count"
})

grouped.rename(columns = {"id", "employee_count"}, inplace = True)
print(grouped)