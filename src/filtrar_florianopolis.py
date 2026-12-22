
from pathlib import Path
import pandas as pd

# Caminho do arquivo de localidades
arquivo = Path("data/raw/renaest/Localidade_DadosAbertos_20250512.csv")

print("Lendo a base de localidades...")

df = pd.read_csv(
    arquivo,
    sep=None,
    engine="python",
    encoding="utf-8-sig",
    dtype=str
)

# Código IBGE de Florianópolis
codigo_floripa = "4205407"

# Filtrar somente Florianópolis
floripa = df[df["codigo_ibge"] == codigo_floripa].copy()

print("\nRegistros encontrados:", len(floripa))

print("\nMunicípios encontrados:")
print(floripa["municipio"].unique())

print("\nPeríodo disponível:")
print("Primeiro ano:", floripa["ano_referencia"].min())
print("Último ano:", floripa["ano_referencia"].max())

print("\nRegistros por ano:")
print(floripa.groupby("ano_referencia").size())

print("\nPrimeiros registros:")
print(
    floripa[
        [
            "chv_localidade",
            "ano_referencia",
            "mes_referencia",
            "municipio",
            "qtde_habitantes",
            "frota_total"
        ]
    ].head(10).to_string(index=False)
)

print("\nÚltimos registros:")
print(
    floripa[
        [
            "chv_localidade",
            "ano_referencia",
            "mes_referencia",
            "municipio",
            "qtde_habitantes",
            "frota_total"
        ]
    ].tail(10).to_string(index=False)
)
