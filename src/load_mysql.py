import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from urllib.parse import quote_plus
from pathlib import Path
caminho = Path(__file__).resolve().parent / "dados.env"
print("Existe?", caminho.exists())
print("Tamanho:", caminho.stat().st_size)
print("Primeiros bytes:", caminho.read_bytes()[:20])

load_dotenv(caminho)

user = os.getenv("DB_USER")
senha = quote_plus(os.getenv("DB_PASSWORD"))
host = os.getenv("DB_HOST")
porta = os.getenv("DB_PORT")
banco = os.getenv("DB_NAME")

engine = create_engine(
    f"mysql+pymysql://{user}:{senha}@{host}:{porta}/{banco}?charset=utf8mb4"
)

arquivos = {
    "dim_tempo": "dim_tempo.csv",
    "fato_ipca": "fato_ipca.csv",
    "fato_mercado_diario": "fato_mercado_diario.csv",
    "fato_pib_anual": "fato_pib_anual.csv",
    "fato_pib_trimestral": "fato_pib_trimestral.csv",
    "fato_trabalho": "fato_trabalho.csv"
}

for tabela, arquivo in arquivos.items():

    caminho_csv = Path("data/gold") / arquivo

    df = pd.read_csv(caminho_csv, encoding="utf-8-sig")

    df.to_sql(
        tabela,
        con=engine,
        if_exists="replace",
        index=False,
        chunksize=1000
    )

    print(f"{tabela}: {len(df)} linhas carregadas.")
print(f"{len(df)} linhas carregadas.")