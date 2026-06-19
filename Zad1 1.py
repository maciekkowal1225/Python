import pandas as pd

df = pd.read_csv("data.csv")

print(df.head())
print(df.dtypes)

for col in ["age", "salary", "hours_worked"] :
    print(f"\n Statystyki dla {col}: ")
    print("Min : ", df[col].min())
    print("Max : ", df[col].max())
    print("Średnia : ", df[col].mean())
    print("Mediana : ", df[col].median())
    print("Odchylene od : ", df[col].std())