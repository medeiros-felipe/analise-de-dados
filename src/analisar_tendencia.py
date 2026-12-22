import pandas as pd
from scipy.stats import pearsonr, spearmanr

# Carregar a base
base = pd.read_csv(
    "data/processed/base_analitica_florianopolis.csv"
)

# Criar uma sequência numérica para representar o tempo
base["indice_tempo"] = range(1, len(base) + 1)

# Variáveis que queremos investigar
variaveis = [
    "quantidade_acidentes",
    "precipitacao_total_mm"
]

for variavel in variaveis:

    pearson, p_pearson = pearsonr(
        base["indice_tempo"],
        base[variavel]
    )

    spearman, p_spearman = spearmanr(
        base["indice_tempo"],
        base[variavel]
    )

    print(f"\nVariável: {variavel}")
    print(f"Pearson: {pearson:.4f} | p-valor: {p_pearson:.4f}")
    print(f"Spearman: {spearman:.4f} | p-valor: {p_spearman:.4f}")