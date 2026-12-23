import pandas as pd
from pathlib import Path

df1 = pd.read_csv("data/silver/desemprego_tratado.csv")
df2 = pd.read_csv("data/silver/rendimentomensal_tratado.csv")


df = pd.merge(df1, df2, on=["data", "trimestre"], how="inner")

print(df.head())

print("Dimensões:", df.shape)

print("\nValores nulos:")
print(df.isna().sum())

print("\nDatas duplicadas:")
print(df["data"].duplicated().sum())

print("\nPeríodo:")
print(df["data"].min(), "até", df["data"].max())
df = pd.merge(
    df1,
    df2,
    on=["data", "trimestre"],
    how="inner",
    validate="one_to_one"
)
datas_path = Path("data/gold/fato_trabalho.csv")
datas_path.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(datas_path, index=False, encoding="utf-8-sig")
print(f"Arquivo CSV criado em: {datas_path.resolve()}")