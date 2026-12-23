import pandas as pd
import json
import os
from pathlib import Path

with open(
    "data/bronze/pibnominaltrimestral.json",
    "r",
    encoding="utf-8"
) as arquivo:
    dados = json.load(arquivo)


def transformar_dados(dados: list[dict]) -> pd.DataFrame:
    """
    Transforma os dados do PIB nominal trimestral em um DataFrame do pandas.

    Args:
        dados (list[dict]): Lista de dicionários contendo os dados do PIB nominal trimestral.

    Returns:
        pd.DataFrame: DataFrame contendo os dados transformados.
    """
    df = pd.DataFrame(dados)
    df = df[1:]
    partes = df["D3N"].str.extract(
    r"(?P<trimestre>[1-4]).*?(?P<ano>\d{4})"
    )

    meses = {
    "1": "01",
    "2": "04",
    "3": "07",
    "4": "10"
    }

    df["data"] = pd.to_datetime(
    partes["ano"] + "-" +
    partes["trimestre"].map(meses) + "-01",
    format="%Y-%m-%d",
    errors="raise"
    )
    df = df.drop(columns=["NC","NN","D1C","D2C","D1N","D2N","D3C","MN","D4C","D4N","MC"])
    df["V"] = pd.to_numeric(df["V"], errors="coerce")
    rename_dict = {
        "V": "valor_nominal",
        "D3N": "trimestre",
        "D4N": "ano"
    }
    
    df = df.rename(columns=rename_dict)
    return df

print("Transformação concluída!")
df = transformar_dados(dados)
os.makedirs("data/silver", exist_ok=True) 
df.to_csv(
    "data/silver/pibnominal_tratado.csv",
    index=False,
    encoding="utf-8-sig"
)
print(df.head())
print(df.isna().sum())
print(df.duplicated().sum())
print(df.info())