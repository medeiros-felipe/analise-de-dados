
from pathlib import Path
import pandas as pd

# Caminhos dos arquivos
arquivo = Path(
    "data/raw/renaest/Acidentes_DadosAbertos_20250512.csv"
)

destino = Path(
    "data/processed/acidentes_florianopolis.csv"
)

# Criar a pasta de destino, caso ainda não exista
destino.parent.mkdir(parents=True, exist_ok=True)

# Código IBGE de Florianópolis
codigo_floripa = "4205407"

# Colunas importantes para nossa análise
colunas = [
    "num_acidente",
    "chv_localidade",
    "data_acidente",
    "ano_acidente",
    "mes_acidente",
    "codigo_ibge",
    "dia_semana",
    "fase_dia",
    "tp_acidente",
    "cond_meteorologica",
    "bairro_acidente",
    "qtde_acidente",
    "qtde_acid_com_obitos",
    "qtde_envolvidos",
    "qtde_feridosilesos",
    "qtde_obitos"
]

print("Iniciando leitura dos acidentes...")
print("Esse processo pode levar alguns minutos.")

# Remover resultado anterior, se existir
if destino.exists():
    destino.unlink()

total_registros = 0
quantidade_blocos = 0
registros_por_ano = {}

# Ler o arquivo em blocos de 100 mil linhas
leitor = pd.read_csv(
    arquivo,
    sep=None,
    engine="python",
    encoding="utf-8-sig",
    dtype=str,
    usecols=colunas,
    chunksize=100000
)

for bloco in leitor:
    quantidade_blocos += 1

    # Selecionar somente Florianópolis
    floripa = bloco[
        bloco["codigo_ibge"] == codigo_floripa
    ].copy()

    if not floripa.empty:
        # Salvar os registros filtrados
        floripa.to_csv(
            destino,
            mode="a",
            index=False,
            header=not destino.exists(),
            encoding="utf-8-sig"
        )

        total_registros += len(floripa)

        # Contabilizar registros por ano
        contagem = floripa["ano_acidente"].value_counts()

        for ano, quantidade in contagem.items():
            registros_por_ano[ano] = (
                registros_por_ano.get(ano, 0) + quantidade
            )

    print(
        f"Blocos processados: {quantidade_blocos} | "
        f"Acidentes encontrados: {total_registros}"
    )

print("\nPROCESSAMENTO FINALIZADO!")
print("Total de registros de Florianópolis:", total_registros)

print("\nRegistros por ano:")

for ano, quantidade in sorted(registros_por_ano.items()):
    print(f"{ano}: {quantidade}")

print("\nArquivo salvo em:", destino)
