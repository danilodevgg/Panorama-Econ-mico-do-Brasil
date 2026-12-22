import pandas as pd
from pathlib import Path
import os

# Caminhos
BASE_DIR = Path(__file__).resolve().parent.parent.parent

ARQUIVO_ENTRADA = BASE_DIR / "data" / "bronze" / "ibovespa.csv"

# Leitura
df = pd.read_csv(
    ARQUIVO_ENTRADA,
    sep=None,
    engine="python",
    encoding="utf-8-sig"
)

df = df.iloc[2:].copy()
df = df.reset_index(drop=True)

df = df.rename(columns={
    "Price": "data",
    "Adj Close": "fechamento_ajustado",
    "Close": "fechamento",
    "High": "maxima",
    "Low": "minima",
    "Open": "abertura",
    "Volume": "volume"
})

# Converter data
df["data"] = pd.to_datetime(df["data"], errors="coerce")

# Colunas numéricas
colunas_numericas = [
    "fechamento_ajustado",
    "fechamento",
    "maxima",
    "minima",
    "abertura",
    "volume"
]

for coluna in colunas_numericas:
    df[coluna] = pd.to_numeric(df[coluna], errors="coerce")

print("Tipos de dados:")
print(df.dtypes)

print("\nValores nulos:")
print(df.isnull().sum())

print("\nPrimeiras linhas:")
print(df.head())

print("\nDuplicatas:")
print(df.duplicated().sum())

# Verificar preços negativos ou iguais a zero
colunas_precos = [
    "fechamento_ajustado",
    "fechamento",
    "maxima",
    "minima",
    "abertura"
]

for coluna in colunas_precos:
    print(f"{coluna}: {(df[coluna] <= 0).sum()} valores inválidos")

# Verificar volume negativo
print("\nVolumes negativos:")
print((df["volume"] < 0).sum())

# Verificar máxima menor que mínima
print("\nMáxima menor que mínima:")
print((df["maxima"] < df["minima"]).sum())

# Verificar abertura fora da faixa diária
print("\nAbertura fora da faixa:")
print((
    (df["abertura"] < df["minima"]) |
    (df["abertura"] > df["maxima"])
).sum())

# Verificar fechamento fora da faixa diária
print("\nFechamento fora da faixa:")
print((
    (df["fechamento"] < df["minima"]) |
    (df["fechamento"] > df["maxima"])
).sum())

# Verificar datas duplicadas
print("\nDatas duplicadas:")
print(df["data"].duplicated().sum())

# Verificar ordenação cronológica
print("\nDados em ordem cronológica:")
print(df["data"].is_monotonic_increasing)


os.makedirs("data/silver", exist_ok=True) 
df.to_csv(
    "data/silver/ibovespa_tratado.csv",
    index=False,
    encoding="utf-8-sig"
)