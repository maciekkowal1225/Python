import pandas as pd
df = pd.read_csv("data_all.cs")

top_salary = df.sort_values(by = "salary", ascending = False).head(10)
print("Top 10 salary : \n", top_salary)

top_hours = df.sort_values(by = "hours_worked", ascending = False).head(5)
print("\nTop 5 hours : \n", top_hours)

it_best = df[df["department"] == "IT"].sort_values(by = "salary", ascending = False).head(1)
print("\nNajlepszy w IT : \n", it_best)

best_hourly = df.sort_values(by = "salary_per_hour", ascending = False).head(1)
print("\nNajlepsza stawka godzinowa : \n", best_hourly)