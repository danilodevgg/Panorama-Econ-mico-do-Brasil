import json
from pathlib import Path
import requests

URL = "https://apisidra.ibge.gov.br/values/t/6381/n1/1/v/4099/p/201601-202512?formato=json"

raiz_projeto = Path(__file__).resolve().parent.parent.parent
caminho_arquivo = raiz_projeto / "data" / "bronze" / "desemprego.json"

dados = requests.get(URL, timeout=60)
dados.raise_for_status()
dados = dados.json()

caminho_arquivo.parent.mkdir(parents=True, exist_ok=True)

# Usa diretamente caminho_arquivo.open() sem redefinir a variável
with caminho_arquivo.open("w", encoding="utf-8") as arquivo:
    json.dump(dados, arquivo, ensure_ascii=False, indent=4)

print("Extração do desemprego concluída")
print(f"Total de registros: {len(dados)}")
