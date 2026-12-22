
from pathlib import Path
import pandas as pd

print("Iniciando inspeção dos dados RENAEST...")

pasta = Path("data/raw/renaest")

arquivos = [
    "Acidentes_DadosAbertos_20250512.csv",
    "Localidade_DadosAbertos_20250512.csv",
    "TipoVeiculo_DadosAbertos_20250512.csv",
    "Vitimas_DadosAbertos_20250512.csv"
]

for nome in arquivos:
    caminho = pasta / nome

    print("\n" + "=" * 70)
    print(f"ARQUIVO: {nome}")

    if not caminho.exists():
        print("Arquivo não encontrado!")
        continue

    try:
        df = pd.read_csv(
            caminho,
            sep=None,
            engine="python",
            encoding="utf-8-sig",
            nrows=5,
            dtype=str
        )

        print("\nCOLUNAS:")
        print(df.columns.tolist())

        print("\nPRIMEIRAS 5 LINHAS:")
        print(df.to_string(index=False))

    except Exception as erro:
        print(f"Erro ao ler arquivo: {erro}")

print("\nInspeção finalizada!")
