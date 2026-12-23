import pandas as pd
import json
import os
from pathlib import Path

with open(
    "data/bronze/selic.json",
    "r",
    encoding="utf-8"
) as arquivo:
    dados = json.load(arquivo)

def transformar_dados(dados: list[dict]) -> pd.DataFrame:
    """
    Transforma os dados da selic em um DataFrame do pandas.

    Args:
        dados (list[dict]): Lista de dicionários contendo os dados da selic.

    Returns:
        pd.DataFrame: DataFrame contendo os dados transformados.
    """
    df = pd.DataFrame(dados)
    df = df[1:]
    df ["data"] = pd.to_datetime(df["data"], format="%d/%m/%Y")
    df ["valor_selic"] = pd.to_numeric(df["valor"], errors="coerce")
    df = df.drop(columns=["valor"])
    return df   


df = transformar_dados(dados)

os.makedirs("data/silver", exist_ok=True)
df.to_csv(
    "data/silver/selic_tratado.csv",
    index=False,
    encoding="utf-8-sig"
)
print(df.head())
print(df.isna().sum())
print(df.duplicated().sum())
print(df.info())
