import pandas as pd

# Carregar a base analítica
base = pd.read_csv(
    "data/processed/base_analitica_florianopolis.csv"
)

# Selecionar as principais variáveis
colunas = [
    "quantidade_acidentes",
    "precipitacao_total_mm",
    "dias_com_chuva",
    "acidentes_por_10mil_habitantes",
    "acidentes_por_10mil_veiculos"
]

# Calcular estatísticas descritivas
resumo = base[colunas].describe()

print("\nESTATÍSTICAS DESCRITIVAS")
print(resumo.round(2))

# Calcular médias por ano
base["ano"] = base["ano_mes"].str[:4]

medias_anuais = base.groupby("ano")[colunas].mean()

print("\nMÉDIAS POR ANO")
print(medias_anuais.round(2))