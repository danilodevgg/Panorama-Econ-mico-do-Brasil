import requests
import json
from pathlib import Path

url = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados"

def baixar_dados(codigo: int, data_inicial: str, data_final: str) -> list[dict]:

    """
    Baixa os dados da série histórica do Banco Central do Brasil (BCB) para o código especificado.

    Args:
        codigo (int): Código da série histórica no BCB.
        data_inicial (str): Data inicial no formato "dd/mm/aaaa".
        data_final (str): Data final no formato "dd/mm/aaaa".

    Returns:
        list[dict]: Lista de dicionários contendo os dados da série histórica.
    """
    url_completa = f"{url.format(codigo=codigo)}?formato=json&dataInicial={data_inicial}&dataFinal={data_final}"
    resposta = requests.get(url_completa, timeout=30)
    resposta.raise_for_status()
    dados = resposta.json()
    if not isinstance(dados, list):
        raise ValueError(f"Resposta inesperada da API do BCB: {dados}")
    return dados

def salvar_dados_em_arquivo(dados: list[dict], caminho_arquivo: str) -> None:
    """
    Salva os dados em um arquivo JSON.

    Args:
        dados (list[dict]): Lista de dicionários contendo os dados a serem salvos.
        caminho_arquivo (str): Caminho do arquivo onde os dados serão salvos.
    """
    with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=4)