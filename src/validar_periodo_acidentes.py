
import pandas as pd

arquivo = "data/processed/acidentes_florianopolis.csv"

print("Lendo os acidentes filtrados...")

df = pd.read_csv(
    arquivo,
    encoding="utf-8-sig",
    dtype=str
)

# Converter a coluna de data para o formato de data do Pandas
df["data_acidente"] = pd.to_datetime(
    df["data_acidente"],
    errors="coerce"
)

print("\nTOTAL DE REGISTROS:", len(df))

print("\nDATAS:")
print("Primeiro acidente:", df["data_acidente"].min())
print("Último acidente:", df["data_acidente"].max())

print("\nDATAS NÃO PREENCHIDAS:")
print(df["data_acidente"].isna().sum())

# Criar uma coluna com ano e mês
df["ano_mes"] = df["data_acidente"].dt.to_period("M")

# Contar acidentes por mês
mensal = (
    df.groupby("ano_mes")
    .size()
    .reset_index(name="quantidade_acidentes")
)

print("\nQUANTIDADE DE MESES ENCONTRADOS POR ANO:")

mensal["ano"] = mensal["ano_mes"].dt.year

print(
    mensal.groupby("ano")["ano_mes"].count()
)

print("\nACIDENTES POR MÊS:")
print(mensal.to_string(index=False))

print("\nREGISTROS POR ANO:")
print(
    df["data_acidente"]
    .dt.year
    .value_counts()
    .sort_index()
)
