
import pandas as pd

print("Iniciando auditoria das métricas...")

colunas = [
    "num_acidente",
    "ano_acidente",
    "mes_acidente",
    "qtde_acidente",
    "qtde_acid_com_obitos",
    "qtde_envolvidos",
    "qtde_feridosilesos",
    "qtde_obitos"
]

df = pd.read_csv(
    "data/processed/acidentes_florianopolis.csv",
    usecols=colunas,
    encoding="utf-8-sig",
    dtype=str
)

# Converter métricas para números
metricas = [
    "qtde_acidente",
    "qtde_acid_com_obitos",
    "qtde_envolvidos",
    "qtde_feridosilesos",
    "qtde_obitos"
]

for coluna in metricas:
    df[coluna] = pd.to_numeric(df[coluna], errors="coerce")

print("\n1. VERIFICAÇÃO DE DUPLICIDADE")
print("Total de linhas:", len(df))
print("Acidentes únicos:", df["num_acidente"].nunique())
print("Identificadores duplicados:", df["num_acidente"].duplicated().sum())

print("\n2. VALORES NULOS")
print(df[metricas].isnull().sum())

print("\n3. VALORES NEGATIVOS")
print((df[metricas] < 0).sum())

print("\n4. COERÊNCIA ENTRE ENVOLVIDOS, FERIDOS E ÓBITOS")

df["diferenca_envolvidos"] = (
    df["qtde_envolvidos"]
    - df["qtde_feridosilesos"]
    - df["qtde_obitos"]
)

print(
    "Registros em que envolvidos != feridos/ilesos + óbitos:",
    (df["diferenca_envolvidos"] != 0).sum()
)

print("\n5. VALORES ENCONTRADOS EM QTDE_ACIDENTE")
print(df["qtde_acidente"].value_counts(dropna=False).head(10))

print("\n6. VALORES ENCONTRADOS EM QTDE_ACID_COM_OBITOS")
print(df["qtde_acid_com_obitos"].value_counts(dropna=False).head(10))

print("\nAuditoria finalizada!")
