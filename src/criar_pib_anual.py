import pandas as pd
from pathlib import Path

df = pd.read_csv("data/silver/pibpercapta_tratado.csv")

df = df[["data", "ano", "valor"]]

df = df.rename(columns={
    "valor": "pib_per_capita"
})

df["data"] = pd.to_datetime(df["data"])

df = df.sort_values("ano").reset_index(drop=True)

print(df.head())
print("\nDimensões:", df.shape)

print("\nValores nulos:")
print(df.isnull().sum())

print("\nAnos duplicados:")
print(df["ano"].duplicated().sum())

pasta_gold = Path("data/gold")
pasta_gold.mkdir(parents=True, exist_ok=True)

pasta_gold = Path("data/gold")
pasta_gold.mkdir(parents=True, exist_ok=True)

df.to_csv(
    pasta_gold / "fato_pib_anual.csv",
    index=False,
    encoding="utf-8-sig"
)