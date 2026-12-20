import yfinance as yf
from pathlib import Path

dados = yf.download(
    "^BVSP",
    start="2016-01-01",
    end="2026-01-01",
    auto_adjust=False
)

caminho = Path("data/bronze/ibovespa.csv")
caminho.parent.mkdir(parents=True, exist_ok=True)

dados.to_csv(caminho)

print("Extração concluída!")
print(dados.head())
print(dados.tail())
print("Registros:", len(dados))