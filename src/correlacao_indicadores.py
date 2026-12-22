import pandas as pd
from scipy.stats import pearsonr, spearmanr

base = pd.read_csv(
    "data/processed/base_analitica_florianopolis.csv"
)

variaveis = [
    "quantidade_acidentes",
    "acidentes_por_10mil_habitantes",
    "acidentes_por_10mil_veiculos"
]

for variavel in variaveis:

    pearson, p_pearson = pearsonr(
        base["precipitacao_total_mm"],
        base[variavel]
    )

    spearman, p_spearman = spearmanr(
        base["precipitacao_total_mm"],
        base[variavel]
    )

    print(f"\nIndicador: {variavel}")
    print(f"Pearson: {pearson:.4f} | p-valor: {p_pearson:.4f}")
    print(f"Spearman: {spearman:.4f} | p-valor: {p_spearman:.4f}")