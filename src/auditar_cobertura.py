
import pandas as pd

# Ler os dados de acidentes filtrados
acidentes = pd.read_csv(
    "data/processed/acidentes_florianopolis.csv",
    encoding="utf-8-sig",
    dtype=str
)

# Ler a base de localidades
localidades = pd.read_csv(
    "data/raw/renaest/Localidade_DadosAbertos_20250512.csv",
    sep=None,
    engine="python",
    encoding="utf-8-sig",
    dtype=str
)

# Filtrar Florianópolis
localidades = localidades[
    localidades["codigo_ibge"] == "4205407"
].copy()

# Criar identificador de ano e mês
acidentes["ano_mes"] = (
    acidentes["ano_acidente"].str.strip()
    + "-"
    + acidentes["mes_acidente"].str.strip().str.zfill(2)
)

localidades["ano_mes"] = (
    localidades["ano_referencia"].str.strip()
    + "-"
    + localidades["mes_referencia"].str.strip().str.zfill(2)
)

# Contar acidentes por mês
contagem_acidentes = (
    acidentes.groupby("ano_mes")
    .size()
    .reset_index(name="quantidade_acidentes")
)

# Selecionar meses de localidades
meses_localidades = localidades[
    ["ano_mes", "qtde_habitantes", "frota_total"]
].drop_duplicates()

# Cruzar as duas bases
auditoria = meses_localidades.merge(
    contagem_acidentes,
    on="ano_mes",
    how="left"
)

# Mostrar meses sem registros de acidentes
auditoria["quantidade_acidentes"] = (
    auditoria["quantidade_acidentes"].fillna(0).astype(int)
)

print("\nAUDITORIA DE COBERTURA - FLORIANÓPOLIS")

print(
    auditoria[
        auditoria["ano_mes"].str.startswith("2024")
    ].to_string(index=False)
)

print("\nMESES DE 2024 SEM REGISTROS DE ACIDENTES:")

sem_registros = auditoria[
    (auditoria["ano_mes"].str.startswith("2024"))
    & (auditoria["quantidade_acidentes"] == 0)
]

print(sem_registros["ano_mes"].tolist())
