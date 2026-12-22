
import pandas as pd
from pathlib import Path

print("Iniciando integração das bases...")

# Ler a base mensal de acidentes
acidentes = pd.read_csv(
    "data/processed/base_mensal_florianopolis.csv",
    encoding="utf-8-sig"
)

# Ler a base mensal de precipitação
chuvas = pd.read_csv(
    "data/processed/precipitacao_mensal_florianopolis.csv",
    encoding="utf-8-sig"
)

# Manter somente 2022 e 2023
acidentes = acidentes[
    acidentes["ano_mes"].str.startswith(("2022", "2023"))
].copy()

# Cruzar as duas fontes pelo ano e mês
base = acidentes.merge(
    chuvas,
    on="ano_mes",
    how="inner",
    validate="one_to_one"
)

# Criar indicadores de acidentes por população e frota
base["acidentes_por_10mil_habitantes"] = (
    base["quantidade_acidentes"]
    / base["qtde_habitantes"]
    * 10000
)

base["acidentes_por_10mil_veiculos"] = (
    base["quantidade_acidentes"]
    / base["frota_total"]
    * 10000
)

# Organizar as colunas principais
colunas = [
    "ano_mes",
    "qtde_habitantes",
    "frota_total",
    "quantidade_acidentes",
    "acidentes_com_obitos",
    "total_feridos_ilesos",
    "total_obitos",
    "precipitacao_total_mm",
    "dias_com_chuva",
    "horas_validas",
    "horas_sem_dados",
    "percentual_cobertura",
    "acidentes_por_10mil_habitantes",
    "acidentes_por_10mil_veiculos"
]

base = base[colunas].sort_values("ano_mes")

# Salvar base integrada
destino = Path(
    "data/processed/base_analitica_florianopolis.csv"
)

base.to_csv(
    destino,
    index=False,
    encoding="utf-8-sig"
)

# Apresentar validações
print("\nINTEGRAÇÃO FINALIZADA!")

print("\nQuantidade de meses:", len(base))
print("Meses duplicados:", base["ano_mes"].duplicated().sum())
print("Meses sem precipitação:", base["precipitacao_total_mm"].isna().sum())

print("\nBase analítica:")
print(base.to_string(index=False))

print("\nArquivo salvo em:", destino)
