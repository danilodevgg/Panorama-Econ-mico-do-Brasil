import pandas as pd
from pathlib import Path

df1 = pd.read_csv("data/silver/pibnominal_tratado.csv")
df2 = pd.read_csv("data/silver/pibreal_tratado.csv")

df = pd.merge(
    df1,
    df2,
    on=["data", "trimestre"],
    how="inner",
    validate="one_to_one"
)

df = df.rename(columns={
    "valor_real": "indice_volume_real"
})

df = df[
    ["data", "trimestre", "valor_nominal", "indice_volume_real"]
]

print(df.head())
print(df.shape)
print(df.isnull().sum())

pasta_gold = Path("data/gold")
pasta_gold.mkdir(parents=True, exist_ok=True)

df.to_csv(
    pasta_gold / "fato_pib_trimestral.csv",
    index=False,
    encoding="utf-8-sig"
)