import pandas as pd
from pathlib import Path

datas = pd.date_range(
    start="2016-01-01",
    end="2025-12-31",
    freq="D"
)

df = pd.DataFrame({
    "data": datas
})
df["ano"] = df["data"].dt.year

df["mes"] = df["data"].dt.month

df["trimestre"] = df["data"].dt.quarter

df["semestre"] = ((df["mes"] - 1) // 6) + 1

df["nome_mes"] = df["data"].dt.month_name(locale="pt_BR.UTF-8")

df["dia"] = df["data"].dt.day

df["dia_semana"] = df["data"].dt.day_of_week
df["data_id"] = df["data"].dt.strftime("%Y%m%d").astype(int)
df["ano_mes"] = df["data"].dt.strftime("%Y-%m")
dias = {
    0: "Segunda-feira",
    1: "Terça-feira",
    2: "Quarta-feira",
    3: "Quinta-feira",
    4: "Sexta-feira",
    5: "Sábado",
    6: "Domingo"
}
df["nome_dia_semana"] = df["dia_semana"].map(dias)
print(df.head())
print(df.info())
print("Datas duplicadas:", df["data"].duplicated().sum())
print("IDs duplicados:", df["data_id"].duplicated().sum())

datas_path = Path("data/gold/dim_tempo.csv")
datas_path.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(datas_path, index=False, encoding="utf-8-sig")
print(f"Arquivo CSV criado em: {datas_path.resolve()}")