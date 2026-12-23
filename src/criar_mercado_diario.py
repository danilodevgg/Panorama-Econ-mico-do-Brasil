import pandas as pd
from pathlib import Path

df = pd.merge(pd.read_csv("data/silver/dolar_tratado.csv"), pd.read_csv("data/silver/selic_tratado.csv"), on="data", how="outer")
df = pd.merge(df, pd.read_csv("data/silver/ibovespa_tratado.csv"), on="data", how="outer")
df = df.sort_values(by="data")
print(df.head(10))
pasta_gold = Path("data/gold")
pasta_gold.mkdir(parents=True, exist_ok=True)
df.to_csv(pasta_gold / "fato_mercado_diario.csv", index=False, encoding="utf-8-sig")


print("\nDimensões:")
print(df.shape)

print("\nValores nulos:")
print(df.isnull().sum())

print("\nDatas duplicadas:")
print(df["data"].duplicated().sum())