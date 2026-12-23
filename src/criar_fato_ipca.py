import pandas as pd
from pathlib import Path

df = pd.read_csv("data/silver/ipca_tratado.csv")

df = df[["data", "indice", "valor"]]

df["data"] = pd.to_datetime(df["data"])

df = df.sort_values(
    ["data", "indice"]
).reset_index(drop=True)
print("Dimensões:", df.shape)

print("\nIndicadores:")
print(df["indice"].value_counts())

print("\nDatas únicas:", df["data"].nunique())

print("\nValores nulos:")
print(df.isnull().sum())

print("\nDuplicatas:")
print(df.duplicated(["data", "indice"]).sum())

pasta_gold = Path("data/gold")
pasta_gold.mkdir(parents=True, exist_ok=True)
df.to_csv(pasta_gold / "fato_ipca.csv", index=False, encoding="utf-8-sig")