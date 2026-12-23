import pandas as pd
from pathlib import Path

pasta = Path("data/silver")

arquivos = [
    "ipca_tratado.csv",
    "desemprego_tratado.csv",
    "rendimentomensal_tratado.csv",
    "pibreal_tratado.csv",
    "pibnominal_tratado.csv",
    "pibpercapta_tratado.csv",
    "dolar_tratado.csv",
    "ibovespa_tratado.csv",
    "selic_tratado.csv"
]

for nome in arquivos:
    df = pd.read_csv(pasta / nome)
    df["data"] = pd.to_datetime(df["data"])
    print("\n", "=" * 50)
    print(nome)
    print("=" * 50)

    print("Data inicial:", df["data"].min())
    print("Data final:", df["data"].max())
    print("Datas duplicadas:", df["data"].duplicated().sum())