
import pandas as pd
from pathlib import Path

print("Iniciando construção da base mensal...")

# 1. Ler os acidentes de Florianópolis
acidentes = pd.read_csv(
    "data/processed/acidentes_florianopolis.csv",
    encoding="utf-8-sig",
    dtype=str
)

# 2. Ler os dados de localidades
localidades = pd.read_csv(
    "data/raw/renaest/Localidade_DadosAbertos_20250512.csv",
    sep=None,
    engine="python",
    encoding="utf-8-sig",
    dtype=str
)

# 3. Filtrar Florianópolis e o período de interesse
localidades = localidades[
    (localidades["codigo_ibge"] == "4205407")
    & (localidades["ano_referencia"].isin(["2022", "2023", "2024", "2025"]))
].copy()

acidentes = acidentes[
    acidentes["ano_acidente"].isin(["2022", "2023", "2024", "2025"])
].copy()

# 4. Criar identificador de ano e mês nas duas bases
acidentes["ano_mes"] = (
    acidentes["ano_acidente"]
    + "-"
    + acidentes["mes_acidente"].str.zfill(2)
)

localidades["ano_mes"] = (
    localidades["ano_referencia"]
    + "-"
    + localidades["mes_referencia"].str.zfill(2)
)

# 5. Converter indicadores numéricos
colunas_numericas = [
    "qtde_acidente",
    "qtde_acid_com_obitos",
    "qtde_envolvidos",
    "qtde_feridosilesos",
    "qtde_obitos"
]

for coluna in colunas_numericas:
    acidentes[coluna] = pd.to_numeric(
        acidentes[coluna],
        errors="coerce"
    )

for coluna in ["qtde_habitantes", "frota_total"]:
    localidades[coluna] = pd.to_numeric(
        localidades[coluna],
        errors="coerce"
    )

# 6. Agrupar acidentes por mês
acidentes_mensais = (
    acidentes.groupby("ano_mes")
    .agg(
        quantidade_acidentes=("num_acidente", "nunique"),
        acidentes_com_obitos=("qtde_acid_com_obitos", "sum"),
        total_envolvidos=("qtde_envolvidos", "sum"),
        total_feridos_ilesos=("qtde_feridosilesos", "sum"),
        total_obitos=("qtde_obitos", "sum")
    )
    .reset_index()
)

# 7. Preparar dados de população e frota
base_localidades = localidades[
    ["ano_mes", "qtde_habitantes", "frota_total"]
].drop_duplicates(subset="ano_mes")

# 8. Cruzar as informações
base_mensal = base_localidades.merge(
    acidentes_mensais,
    on="ano_mes",
    how="left",
    indicator=True
)

# Não substituir meses sem acidentes registrados por zero.
# Eles permanecerão como valores ausentes.
base_mensal["situacao_dados"] = base_mensal["_merge"].map({
    "both": "COM REGISTROS",
    "left_only": "SEM REGISTROS NA BASE"
})

base_mensal = base_mensal.drop(columns="_merge")

# 9. Organizar cronologicamente
base_mensal = base_mensal.sort_values("ano_mes")

# 10. Salvar resultado
destino = Path("data/processed/base_mensal_florianopolis.csv")

base_mensal.to_csv(
    destino,
    index=False,
    encoding="utf-8-sig"
)

print("\nBASE MENSAL CRIADA!")
print("\nTotal de meses:", len(base_mensal))

print("\nResultado:")
print(base_mensal.to_string(index=False))

print("\nArquivo salvo em:", destino)
