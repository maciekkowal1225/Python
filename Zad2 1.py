import pandas as pd

df1 = pd.read_csv("data.csv")
df2 = pd.read_csv("dataset2.csv")
df3 = pd.read_csv("dataset3.csv")

df_all = df1.merge(df2,on = "id").merge(df3,on = "id")

df_all.to_csv("data_all.csv", index = False)

print(df_all.head())