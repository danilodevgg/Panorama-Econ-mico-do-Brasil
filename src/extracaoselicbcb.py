import requests
import json
from pathlib import Path
from bcb import baixar_dados
from bcb import salvar_dados_em_arquivo

url = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados"

dados = baixar_dados(codigo=432, data_inicial="01/01/2016", data_final="31/12/2025")
salvar_dados_em_arquivo(dados, "data/bronze/selic.json")

print(f"{len(dados)} registros salvos")
