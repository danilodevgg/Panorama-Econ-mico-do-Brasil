import pandas as pd
import json
import os
from pathlib import Path

with open(
    "data/bronze/rendimentomensal.json",
    "r",
    encoding="utf-8"
) as arquivo:
    dados = json.load(arquivo)


def transformar_dados(dados: list[dict]) -> pd.DataFrame:
    """
    Transforma os dados do rendimento mensal em um DataFrame do pandas.

    Args:
        dados (list[dict]): Lista de dicionários contendo os dados do rendimento mensal.

    Returns:
        pd.DataFrame: DataFrame contendo os dados transformados.
    """
    df = pd.DataFrame(dados)
    df = df[1:]
    df["data"] = pd.to_datetime(df["D3C"], format="%Y%m")
    df = df.drop(columns=["NC","NN","D1C","D2C","D1N","D2N","D3C","MN","MC"])
    df["V"] = pd.to_numeric(df["V"], errors="coerce")
    rename_dict = {
        "V": "valor_rendimento",
        "D3N": "trimestre",
        "data": "data"
    }
    
    df = df.rename(columns=rename_dict)
    return df

print("Transformação concluída!")
df = transformar_dados(dados)
os.makedirs("data/silver", exist_ok=True) 
df.to_csv(
    "data/silver/rendimentomensal_tratado.csv",
    index=False,
    encoding="utf-8-sig"
)
print(df.head())
print(df.isna().sum())
print(df.duplicated().sum())
print(df.info())